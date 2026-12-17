"""Problem 2: Means to an End - insert/query a running mean over 9-byte messages."""

import asyncio
import struct


class PriceStore:
    def __init__(self):
        self.total = 0
        self.count = 0

    def insert(self, timestamp, price):
        self.total += price
        self.count += 1

    def query(self, start, end):
        if self.count == 0:
            return 0
        return self.total // self.count


async def handle(reader, writer):
    store = PriceStore()
    try:
        while True:
            message = await reader.readexactly(9)
            kind = message[0:1]
            a, b = struct.unpack(">ii", message[1:9])
            if kind == b"I":
                store.insert(a, b)
            elif kind == b"Q":
                writer.write(struct.pack(">i", store.query(a, b)))
                await writer.drain()
            else:
                break
    except (asyncio.IncompleteReadError, ConnectionResetError, BrokenPipeError):
        pass
    finally:
        writer.close()


async def serve(host="0.0.0.0", port=9002):
    return await asyncio.start_server(handle, host, port)


async def _run():
    server = await serve(port=9002)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
