"""Problem 9: Job Centre - a priority job queue over newline-delimited JSON."""

import asyncio
import json
import re

QUEUE_NAME = re.compile(r"^[A-Za-z0-9]+$")


def error(message):
    return {"status": "error", "error": message}


class Job:
    def __init__(self, job_id, queue, job, pri):
        self.id = job_id
        self.queue = queue
        self.job = job
        self.pri = pri


class JobCentre:
    def __init__(self):
        self.queues = {}          # name -> list of Job
        self.jobs = {}            # id -> Job
        self.waiters = []         # list of (queues, future)
        self.next_id = 1

    # -- validation ------------------------------------------------------
    @staticmethod
    def valid_queues(names):
        return (
            isinstance(names, list)
            and names
            and all(isinstance(n, str) and QUEUE_NAME.match(n) for n in names)
        )

    def _wake_waiters(self):
        for waiter in list(self.waiters):
            queues, future = waiter
            if future.done():
                self.waiters.remove(waiter)
                continue
            job = self._take(queues)
            if job is not None:
                self.waiters.remove(waiter)
                future.set_result(job)

    def _take(self, queues):
        best = None
        for name in queues:
            for job in self.queues.get(name, []):
                if best is None or job.pri > best.pri:
                    best = job
        if best is not None:
            self.queues[best.queue].remove(best)
            return best
        return None

    # -- requests --------------------------------------------------------
    async def put(self, request):
        queue, job, pri = request.get("queue"), request.get("job"), request.get("pri")
        if not (isinstance(queue, str) and QUEUE_NAME.match(queue)):
            return error("Invalid queue name.")
        if not isinstance(job, dict):
            return error("Job must be an object.")
        if isinstance(pri, bool) or not isinstance(pri, (int, float)):
            return error("Invalid priority.")
        entry = Job(self.next_id, queue, job, pri)
        self.next_id += 1
        self.jobs[entry.id] = entry
        self.queues.setdefault(queue, []).append(entry)
        self._wake_waiters()
        return {"status": "ok", "id": entry.id}

    async def get(self, request):
        queues = request.get("queues")
        if not self.valid_queues(queues):
            return error("Invalid queues.")
        wait = request.get("wait", False)
        if not isinstance(wait, bool):
            return error("Invalid wait flag.")
        job = self._take(queues)
        if job is None:
            if not wait:
                return {"status": "no-job"}
            future = asyncio.get_running_loop().create_future()
            self.waiters.append((queues, future))
            job = await future
        return {"status": "ok", "id": job.id, "job": job.job, "pri": job.pri, "queue": job.queue}

    async def delete(self, request):
        job_id = request.get("id")
        if isinstance(job_id, bool) or not isinstance(job_id, int):
            return error("Invalid id.")
        job = self.jobs.pop(job_id, None)
        if job is None:
            return error("No such job.")
        if job in self.queues.get(job.queue, []):
            self.queues[job.queue].remove(job)
        return {"status": "ok"}

    async def abort(self, request):
        job_id = request.get("id")
        if isinstance(job_id, bool) or not isinstance(job_id, int):
            return error("Invalid id.")
        if job_id not in self.jobs:
            return error("No such job.")
        return {"status": "ok"}

    async def dispatch(self, request):
        if not isinstance(request, dict):
            return error("Request must be an object.")
        kind = request.get("request")
        handler = {"put": self.put, "get": self.get, "delete": self.delete,
                   "abort": self.abort}.get(kind)
        if handler is None:
            return error("Unrecognised request type.")
        return await handler(request)


async def handle(reader, writer, centre):
    try:
        while True:
            line = await reader.readline()
            if not line:
                break
            try:
                request = json.loads(line)
            except json.JSONDecodeError:
                response = error("Invalid JSON.")
            else:
                response = await centre.dispatch(request)
            writer.write(json.dumps(response).encode() + b"\n")
            await writer.drain()
    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        writer.close()


async def serve(host="0.0.0.0", port=9009, centre=None):
    centre = centre or JobCentre()

    async def handler(reader, writer):
        await handle(reader, writer, centre)

    server = await asyncio.start_server(handler, host, port)
    server.centre = centre
    return server


async def _run():
    server = await serve(port=9009)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(_run())
