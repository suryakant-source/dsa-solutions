"""Problem 3: Budget Chat - a minimal chat room."""

import asyncio


class ChatServer:
    def __init__(self):
        self.clients = {}

    async def broadcast(self, line, exclude=None):
        for writer in list(self.clients):
            if writer is exclude:
                continue
            try:
                writer.write((line + "\n").encode())
                await writer.drain()
            except (ConnectionResetError, BrokenPipeError):
                self.drop(writer)

    def drop(self, writer):
        name = self.clients.pop(writer, None)
        try:
            writer.close()
        except Exception:
            pass
        return name

    async def handle(self, reader, writer):
        try:
            raw = await reader.readline()
            if not raw:
                return
            name = raw.decode("utf-8", "replace").strip()
            if not name or not name.isalnum():
                return
            self.clients[writer] = name
            await self.broadcast("* %s has entered the room" % name, exclude=writer)
            while True:
                raw = await reader.readline()
                if not raw:
                    break
                message = raw.decode("utf-8", "replace").rstrip("\n")
                await self.broadcast("[%s] %s" % (name, message), exclude=writer)
        except (ConnectionResetError, BrokenPipeError):
            pass
        finally:
            name = self.drop(writer)
            if name:
                await self.broadcast("* %s has left the room" % name)


async def serve(host="0.0.0.0", port=9003):
    chat = ChatServer()
    server = await asyncio.start_server(chat.handle, host, port)
    server.chat = chat
    return server


async def _run():
    server = await serve(port=9003)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
