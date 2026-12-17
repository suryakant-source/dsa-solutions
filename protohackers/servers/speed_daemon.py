"""Problem 6: Speed Daemon - average speed enforcement for Freedom Island."""

import asyncio
import struct
import time

# message types
ERROR = 0x10
PLATE = 0x20
TICKET = 0x21
WANT_HEARTBEAT = 0x40
HEARTBEAT = 0x41
I_AM_CAMERA = 0x80
I_AM_DISPATCHER = 0x81


def read_str(data, offset):
    length = data[offset]
    offset += 1
    if offset + length > len(data):
        raise ValueError("truncated string")
    return data[offset:offset + length], offset + length


class Client:
    def __init__(self, writer):
        self.writer = writer
        self.kind = None            # "camera" or "dispatcher"
        self.road = self.mile = self.limit = None
        self.roads = []
        self.heartbeat_task = None


class SpeedDaemon:
    def __init__(self):
        self.cameras = {}
        self.dispatchers = {}       # road -> list of Client
        self.observations = {}      # (plate, road) -> list of (timestamp, mile)
        self.pending = []           # (road, ticket bytes)

    # -- ticket logic ----------------------------------------------------
    def observe(self, client, plate, timestamp):
        key = (plate, client.road)
        history = self.observations.setdefault(key, [])
        previous = None
        for ts, mile in history:
            if ts < timestamp and (previous is None or ts > previous[0]):
                previous = (ts, mile)
        history.append((timestamp, client.mile))
        if previous is None:
            return
        ts1, mile1 = previous
        if timestamp == ts1:
            return
        # speed is reported in hundredths of a mile per hour
        speed = (client.mile - mile1) * 3600 * 100 // (timestamp - ts1)
        if speed <= client.limit * 100:
            return
        ticket = struct.pack(">B", TICKET) + self._str(plate) + struct.pack(
            ">HHIHIH", client.road, mile1, ts1, client.mile, timestamp, speed)
        # a ticket resets the baseline: the next observation starts a new segment
        history.remove(previous)
        self.dispatch(client.road, ticket)

    @staticmethod
    def _str(text):
        return bytes([len(text)]) + text

    def dispatch(self, road, ticket):
        targets = self.dispatchers.get(road) or []
        if targets:
            target = targets[0]
            try:
                target.writer.write(ticket)
            except (ConnectionResetError, BrokenPipeError):
                pass
        else:
            self.pending.append((road, ticket))

    def register_dispatcher(self, client):
        for road in client.roads:
            self.dispatchers.setdefault(road, []).append(client)
        remaining = []
        for road, ticket in self.pending:
            if road in client.roads:
                try:
                    client.writer.write(ticket)
                except (ConnectionResetError, BrokenPipeError):
                    pass
            else:
                remaining.append((road, ticket))
        self.pending = remaining

    def unregister(self, client):
        if client.kind == "camera":
            self.cameras.pop(client.writer, None)
        elif client.kind == "dispatcher":
            for road in client.roads:
                if client in self.dispatchers.get(road, []):
                    self.dispatchers[road].remove(client)


async def heartbeat_loop(client, interval_deciseconds):
    interval = interval_deciseconds / 10
    try:
        while True:
            await asyncio.sleep(interval)
            client.writer.write(struct.pack(">BI", HEARTBEAT, int(time.time())))
            await client.writer.drain()
    except (asyncio.CancelledError, ConnectionResetError, BrokenPipeError):
        pass


async def error(writer, message):
    writer.write(struct.pack(">B", ERROR) + bytes([len(message)]) + message)
    try:
        await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass


async def handle(reader, writer, daemon):
    client = Client(writer)
    try:
        while True:
            header = await reader.readexactly(1)
            kind = header[0]
            if kind == I_AM_CAMERA:
                body = await reader.readexactly(6)
                if client.kind:
                    await error(writer, b"already identified")
                    return
                client.kind = "camera"
                client.road, client.mile, client.limit = struct.unpack(">HHH", body)
                daemon.cameras[writer] = client
            elif kind == I_AM_DISPATCHER:
                count = (await reader.readexactly(1))[0]
                roads = list(struct.unpack(">%dH" % count, await reader.readexactly(2 * count)))
                if client.kind:
                    await error(writer, b"already identified")
                    return
                client.kind = "dispatcher"
                client.roads = roads
                daemon.register_dispatcher(client)
            elif kind == WANT_HEARTBEAT:
                interval = struct.unpack(">I", await reader.readexactly(4))[0]
                if client.heartbeat_task:
                    client.heartbeat_task.cancel()
                if interval:
                    client.heartbeat_task = asyncio.create_task(
                        heartbeat_loop(client, interval))
            elif kind == PLATE:
                if client.kind != "camera":
                    await error(writer, b"not a camera")
                    return
                raw = await reader.readexactly(1)
                length = raw[0]
                plate = await reader.readexactly(length)
                timestamp = struct.unpack(">I", await reader.readexactly(4))[0]
                daemon.observe(client, plate, timestamp)
            else:
                await error(writer, b"illegal msg")
                return
    except (asyncio.IncompleteReadError, ConnectionResetError, BrokenPipeError):
        pass
    finally:
        if client.heartbeat_task:
            client.heartbeat_task.cancel()
        daemon.unregister(client)
        writer.close()


async def serve(host="0.0.0.0", port=9006, daemon=None):
    daemon = daemon or SpeedDaemon()

    async def handler(reader, writer):
        await handle(reader, writer, daemon)

    server = await asyncio.start_server(handler, host, port)
    server.daemon = daemon
    return server


async def _run():
    server = await serve(port=9006)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
