"""Problem 5: Mob in the Middle - a proxy that swaps buy and sell in chat."""

import asyncio

SWAPS = {b"buy": b"sell", b"sell": b"buy"}


def rewrite(line):
    """Swap the words buy and sell, case-insensitively, keeping the case."""
    out = []
    i = 0
    lowered = line.lower()
    while i < len(line):
        if lowered.startswith(b"sell", i):
            word, replacement = b"sell", b"buy"
        elif lowered.startswith(b"buy", i):
            word, replacement = b"buy", b"sell"
        else:
            out.append(line[i:i + 1])
            i += 1
            continue
        original = line[i:i + len(word)]
        if original.isupper():
            replacement = replacement.upper()
        elif original[:1].isupper():
            replacement = replacement.capitalize()
        out.append(replacement)
        i += len(word)
    return b"".join(out)


async def pipe(reader, writer, transform=False):
    try:
        while True:
            line = await reader.readline()
            if not line:
                break
            if transform:
                line = rewrite(line)
            writer.write(line)
            await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        try:
            writer.close()
        except Exception:
            pass


async def serve(host="0.0.0.0", port=9005, upstream_host="127.0.0.1", upstream_port=9003):
    async def handler(reader, writer):
        up_reader, up_writer = await asyncio.open_connection(upstream_host, upstream_port)
        await asyncio.gather(
            pipe(reader, up_writer, transform=True),
            pipe(up_reader, writer),
        )
    return await asyncio.start_server(handler, host, port)


async def _run():
    server = await serve(port=9005)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
