"""Problem 4: Unusual Database Program - a key/value store over UDP.

"version" is reserved, and the server must not answer a request for it.
"""

import asyncio


class KVServer(asyncio.DatagramProtocol):
    def __init__(self):
        self.data = {"version": "protohackers-kv-1.0"}
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        text = data.decode("utf-8", "replace")
        if "=" in text:
            key, value = text.split("=", 1)
            if key != "version":
                if value == "":
                    self.data.pop(key, None)     # an empty value deletes the key
                else:
                    self.data[key] = value
            return
        if text == "version":
            return                      # never answer a bare "version" request
        if text in self.data:
            self.transport.sendto(("%s=%s" % (text, self.data[text])).encode(), addr)


async def serve(host="127.0.0.1", port=9004):
    loop = asyncio.get_running_loop()
    return await loop.create_datagram_endpoint(KVServer, local_addr=(host, port))


async def _run():
    transport, _ = await serve(host="0.0.0.0", port=9004)
    await asyncio.sleep(3600 * 24)


if __name__ == "__main__":
    asyncio.run(_run())
