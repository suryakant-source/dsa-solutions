"""Problem 1: Prime Time - answer isPrime questions over newline-delimited JSON."""

import asyncio
import json
import math


def is_prime(n):
    if isinstance(n, bool) or not isinstance(n, int):
        return False
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if n % d == 0:
            return False
    return True


def answer(line):
    try:
        request = json.loads(line)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return {"method": "isPrime", "prime": False}
    if not isinstance(request, dict) or request.get("method") != "isPrime":
        return {"method": "isPrime", "prime": False}
    return {"method": "isPrime", "prime": is_prime(request.get("number"))}


async def handle(reader, writer):
    try:
        while True:
            line = await reader.readline()
            if not line:
                break
            writer.write(json.dumps(answer(line.decode("utf-8", "replace"))).encode() + b"\n")
            await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        writer.close()


async def serve(host="0.0.0.0", port=9001):
    return await asyncio.start_server(handle, host, port)


async def _run():
    server = await serve(port=9001)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
