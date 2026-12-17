"""Problem 8: Insecure Sockets Layer - a custom cipher spec over TCP.

The client opens with a cipher spec (a byte script terminated by 0x00), and
everything after that is obfuscated by it: the server decodes requests with the
inverse and encodes responses with the spec itself. A spec that changes nothing
is rejected by dropping the connection.
"""

import asyncio


def reverse_bits(b):
    b = ((b & 0xF0) >> 4) | ((b & 0x0F) << 4)
    b = ((b & 0xCC) >> 2) | ((b & 0x33) << 2)
    b = ((b & 0xAA) >> 1) | ((b & 0x55) << 1)
    return b & 0xFF


class BadSpec(Exception):
    pass


class Cipher:
    END, REVERSE, XOR, XORPOS, ADD, ADDPOS = 0, 1, 2, 3, 4, 5

    def __init__(self, spec):
        self.ops = []
        i = 0
        while i < len(spec):
            op = spec[i]
            i += 1
            if op == self.END:
                break
            if op in (self.XOR, self.ADD):
                if i >= len(spec):
                    raise BadSpec("truncated operand")
                self.ops.append((op, spec[i]))
                i += 1
            elif op in (self.REVERSE, self.XORPOS, self.ADDPOS):
                self.ops.append((op, None))
            else:
                raise BadSpec("unknown operation %02x" % op)

    def _byte(self, b, pos, inverse):
        for op, arg in (reversed(self.ops) if inverse else self.ops):
            if op == self.REVERSE:
                b = reverse_bits(b)
            elif op == self.XOR:
                b ^= arg
            elif op == self.XORPOS:
                b ^= pos & 0xFF
            elif op == self.ADD:
                b = (b + (256 - arg if inverse else arg)) & 0xFF
            elif op == self.ADDPOS:
                step = pos & 0xFF
                b = (b - step if inverse else b + step) & 0xFF
        return b

    def apply(self, data, position=0):
        return bytes(self._byte(b, position + i, False) for i, b in enumerate(data))

    def apply_inverse(self, data, position=0):
        return bytes(self._byte(b, position + i, True) for i, b in enumerate(data))

    def is_noop(self):
        """True if the cipher leaves every byte alone, which the spec forbids."""
        for pos in range(8):
            for b in range(256):
                if self._byte(b, pos, False) != b:
                    return False
        return True


def parse_request(line):
    """'10x toy car,15x dog' -> (15, 'dog')."""
    best = None
    for item in line.split(b","):
        item = item.strip()
        if b"x " not in item:
            continue
        count, toy = item.split(b"x ", 1)
        try:
            count = int(count)
        except ValueError:
            continue
        if best is None or count > best[0]:
            best = (count, toy)
    return best


def answer(line):
    best = parse_request(line)
    if best is None:
        return b""
    return b"%dx %s" % (best[0], best[1])


async def handle(reader, writer):
    try:
        spec = bytearray()
        while True:
            byte = await reader.readexactly(1)
            spec += byte
            if byte == b"\x00":
                break
            if len(spec) > 80:
                return
        cipher = Cipher(bytes(spec))
    except (BadSpec, asyncio.IncompleteReadError):
        writer.close()
        return
    if cipher.is_noop():
        writer.close()
        return

    in_pos = 0
    out_pos = 0
    buffered = b""
    try:
        while True:
            data = await reader.read(4096)
            if not data:
                break
            buffered += cipher.apply_inverse(data, in_pos)
            in_pos += len(data)
            while b"\n" in buffered:
                line, buffered = buffered.split(b"\n", 1)
                response = answer(line) + b"\n"
                writer.write(cipher.apply(response, out_pos))
                out_pos += len(response)
                await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        writer.close()


async def serve(host="0.0.0.0", port=9008):
    return await asyncio.start_server(handle, host, port)


async def _run():
    server = await serve(port=9008)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
