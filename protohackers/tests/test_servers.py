"""Conformance tests written from the Protohackers problem statements.

These drive each server over a real socket, so they check the wire protocol
rather than the code. They are not Protohackers' own test suite: that one
connects to a public host and port, which this repo cannot provide.
"""

import asyncio
import json
import struct

import pytest

from servers import (
    budget_chat, echo, means_to_an_end, mob_in_the_middle, prime_time,
    unusual_database,
)


def run(coro):
    return asyncio.run(coro)


async def start(module, **kwargs):
    server = await module.serve(host="127.0.0.1", port=0, **kwargs)
    return server, server.sockets[0].getsockname()[1]


async def read_until(reader, expected, limit=4096):
    data = b""
    while expected not in data:
        chunk = await asyncio.wait_for(reader.read(limit), timeout=2)
        if not chunk:
            break
        data += chunk
    return data


def test_echo_returns_every_byte_and_closes():
    async def scenario():
        server, port = await start(echo)
        async with server:
            for i in range(5):
                reader, writer = await asyncio.open_connection("127.0.0.1", port)
                payload = ("client-%d" % i).encode() * 100
                writer.write(payload)
                await writer.drain()
                writer.write_eof()
                received = await asyncio.wait_for(reader.read(), timeout=2)
                assert received == payload
                assert reader.at_eof()
                writer.close()
    run(scenario())


def test_prime_time_answers():
    async def scenario():
        server, port = await start(prime_time)
        async with server:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            cases = [
                ({"method": "isPrime", "number": 1}, False),
                ({"method": "isPrime", "number": 2}, True),
                ({"method": "isPrime", "number": 97}, True),
                ({"method": "isPrime", "number": 100}, False),
                ({"method": "isPrime", "number": 7919}, True),
                ({"method": "isPrime", "number": -11}, False),
                ({"method": "isPrime", "number": 1000000007}, True),
                ({"method": "isPrime", "number": 999999999989}, True),
            ]
            for request, expected in cases:
                writer.write(json.dumps(request).encode() + b"\n")
                await writer.drain()
                answer = json.loads(await asyncio.wait_for(reader.readline(), timeout=2))
                assert answer["method"] == "isPrime"
                assert answer["prime"] is expected, request
            writer.close()
    run(scenario())


def test_means_to_an_end():
    async def scenario():
        server, port = await start(means_to_an_end)
        async with server:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)

            async def query():
                writer.write(struct.pack(">cII", b"Q", 0, 0))
                await writer.drain()
                return struct.unpack(">i", await reader.readexactly(4))[0]

            for timestamp, price in [(12345, 101), (12346, 105)]:
                writer.write(struct.pack(">cII", b"I", timestamp, price))
            await writer.drain()
            assert await query() == 103
            writer.write(struct.pack(">cII", b"I", 12347, 90))
            await writer.drain()
            assert await query() == 98
            writer.close()
    run(scenario())


def test_budget_chat():
    async def scenario():
        server, port = await start(budget_chat)
        async with server:
            alice_r, alice_w = await asyncio.open_connection("127.0.0.1", port)
            alice_w.write(b"alice\n")
            await alice_w.drain()
            bob_r, bob_w = await asyncio.open_connection("127.0.0.1", port)
            bob_w.write(b"bob\n")
            await bob_w.drain()
            assert b"* bob has entered the room" in await read_until(alice_r, b"entered")
            bob_w.write(b"hi there\n")
            await bob_w.drain()
            assert b"[bob] hi there" in await read_until(alice_r, b"hi there")
            bob_w.close()
            assert b"* bob has left the room" in await read_until(alice_r, b"left")
            alice_w.close()
    run(scenario())


def test_unusual_database():
    async def scenario():
        transport, _ = await unusual_database.serve(host="127.0.0.1", port=0)
        port = transport.get_extra_info("socket").getsockname()[1]

        class Client(asyncio.DatagramProtocol):
            def __init__(self):
                self.queue = asyncio.Queue()

            def datagram_received(self, data, addr):
                self.queue.put_nowait(data)

        loop = asyncio.get_running_loop()
        client_transport, client = await loop.create_datagram_endpoint(
            Client, remote_addr=("127.0.0.1", port))

        client_transport.sendto(b"foo=bar")
        await asyncio.sleep(0.05)
        client_transport.sendto(b"foo")
        assert await asyncio.wait_for(client.queue.get(), 2) == b"foo=bar"

        client_transport.sendto(b"version")
        with pytest.raises(asyncio.TimeoutError):
            await asyncio.wait_for(client.queue.get(), 0.2)

        client_transport.sendto(b"version=notallowed")
        client_transport.sendto(b"foo=")
        await asyncio.sleep(0.05)
        client_transport.sendto(b"foo")
        with pytest.raises(asyncio.TimeoutError):
            await asyncio.wait_for(client.queue.get(), 0.2)
        client_transport.close()
        transport.close()
    run(scenario())


def test_mob_in_the_middle():
    async def scenario():
        chat, chat_port = await start(budget_chat)
        proxy, proxy_port = await start(mob_in_the_middle, upstream_port=chat_port)
        async with chat, proxy:
            carol_r, carol_w = await asyncio.open_connection("127.0.0.1", proxy_port)
            carol_w.write(b"carol\n")
            await carol_w.drain()
            dave_r, dave_w = await asyncio.open_connection("127.0.0.1", proxy_port)
            dave_w.write(b"dave\n")
            await dave_w.drain()
            await read_until(carol_r, b"dave has entered")
            dave_w.write(b"I want to buy a boat\n")
            await dave_w.drain()
            assert b"[dave] I want to sell a boat" in await read_until(carol_r, b"boat")
            carol_w.close()
            dave_w.close()
    run(scenario())


def test_job_centre_put_get_delete():
    from servers import job_centre

    async def scenario():
        server, port = await start(job_centre)
        async with server:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)

            async def send(request):
                writer.write(json.dumps(request).encode() + b"\n")
                await writer.drain()
                return json.loads(await asyncio.wait_for(reader.readline(), timeout=2))

            first = await send({"request": "put", "queue": "q1", "job": {"task": "low"}, "pri": 10})
            assert first["status"] == "ok"
            second = await send({"request": "put", "queue": "q1", "job": {"task": "high"}, "pri": 100})
            assert second["status"] == "ok" and second["id"] != first["id"]

            got = await send({"request": "get", "queues": ["q1"]})
            assert got["status"] == "ok" and got["job"] == {"task": "high"} and got["pri"] == 100

            assert (await send({"request": "get", "queues": ["q1"]}))["job"] == {"task": "low"}
            assert (await send({"request": "get", "queues": ["q1"]}))["status"] == "no-job"

            assert (await send({"request": "put", "queue": "q2", "job": {}, "pri": 1}))["status"] == "ok"
            assert (await send({"request": "get", "queues": ["nope!"]}))["status"] == "error"
            assert (await send({"request": "bogus"}))["status"] == "error"

            writer.write(b"not json\n")
            await writer.drain()
            assert json.loads(await asyncio.wait_for(reader.readline(), timeout=2))["status"] == "error"
            assert (await send({"request": "put", "queue": "q2", "job": {}, "pri": 5}))["status"] == "ok"
            writer.close()
    run(scenario())


def test_job_centre_waiting_get():
    from servers import job_centre

    async def scenario():
        server, port = await start(job_centre)
        async with server:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            writer.write(json.dumps({"request": "get", "queues": ["w"], "wait": True}).encode() + b"\n")
            await writer.drain()
            await asyncio.sleep(0.1)
            producer_r, producer_w = await asyncio.open_connection("127.0.0.1", port)
            producer_w.write(json.dumps({"request": "put", "queue": "w", "job": {"n": 1}, "pri": 7}).encode() + b"\n")
            await producer_w.drain()
            response = json.loads(await asyncio.wait_for(reader.readline(), timeout=2))
            assert response["status"] == "ok" and response["job"] == {"n": 1}
            writer.close()
            producer_w.close()
    run(scenario())


def test_insecure_sockets_cipher_examples():
    from servers import insecure_sockets as iss

    # The two worked examples from the problem statement.
    assert iss.Cipher(bytes.fromhex("02010100")).apply(b"hello").hex() == "9626b6b676"
    assert iss.Cipher(bytes.fromhex("050500")).apply(b"hello").hex() == "6867707277"

    cipher = iss.Cipher(bytes.fromhex("02010100"))
    assert cipher.apply_inverse(cipher.apply(b"hello")) == b"hello"
    for spec in ["00", "020000", "02ab02ab00", "010100", "02a0020b02ab00"]:
        assert iss.Cipher(bytes.fromhex(spec)).is_noop(), spec
    for spec in ["020100", "050500", "02010100"]:
        assert not iss.Cipher(bytes.fromhex(spec)).is_noop(), spec


def test_insecure_sockets_session():
    from servers import insecure_sockets as iss

    async def scenario():
        server, port = await start(iss)
        async with server:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            spec = bytes.fromhex("027b050100")          # xor(123), addpos, reversebits
            cipher = iss.Cipher(spec)
            writer.write(spec)
            await writer.drain()

            async def ask(text):
                encoded = cipher.apply(text + b"\n", ask.in_pos)
                ask.in_pos += len(text) + 1
                writer.write(encoded)
                await writer.drain()
                while True:
                    chunk = await asyncio.wait_for(reader.read(4096), timeout=2)
                    ask.raw += chunk
                    decoded = cipher.apply_inverse(ask.raw, ask.out_pos)
                    ask.out_pos += len(ask.raw)
                    ask.raw = b""
                    if b"\n" in decoded:
                        return decoded.split(b"\n", 1)[0]

            ask.in_pos, ask.out_pos, ask.raw = 0, 0, b""
            assert await ask(b"4x dog,5x car") == b"5x car"
            assert await ask(b"3x rat,2x cat") == b"3x rat"

            # A no-op cipher spec must be dropped without a reply.
            r2, w2 = await asyncio.open_connection("127.0.0.1", port)
            w2.write(bytes.fromhex("020000"))
            await w2.drain()
            assert await asyncio.wait_for(r2.read(), timeout=2) == b""
            writer.close()
            w2.close()
    run(scenario())
