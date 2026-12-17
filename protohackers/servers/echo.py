"""Problem 0: Smoke Test - a TCP echo server (RFC 862).

Echo every byte back; when the client shuts down its sending side, finish
sending and close so the client sees end-of-file.
"""

import asyncio


async def handle(reader, writer):
    try:
        while True:
            data = await reader.read(4096)
            if not data:
                break
            writer.write(data)
            await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        try:
            writer.close()
        except Exception:
            pass


async def serve(host="0.0.0.0", port=9000):
    return await asyncio.start_server(handle, host, port)


async def _run():
    server = await serve(port=9000)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
