# Protohackers

Servers for the twelve [Protohackers](https://protohackers.com/) network
challenges, in Python with asyncio and the standard library only.

```
python3 -m pytest tests/ -q
```

## How these are verified

Protohackers' own checker connects to a **public host and port**. There is no
public address behind this repo, so these servers have not been submitted to it
and nothing here claims a graded pass.

What the tests do instead: they start each server on a loopback port and speak
the protocol from the problem statement over a real socket - five simultaneous
echo clients with a half-close, JSON lines, the 9-byte insert/query framing, a
two-client chat room, UDP set/get/delete with the reserved `version` key, and a
proxy that swaps buy and sell in a live chat. Those are the behaviours the
problem statements describe.

## Servers

| Problem | File | Local tests |
| :-- | :-- | :-- |
| 0 Smoke Test | `servers/echo.py` | passing |
| 1 Prime Time | `servers/prime_time.py` | passing |
| 2 Means to an End | `servers/means_to_an_end.py` | passing |
| 3 Budget Chat | `servers/budget_chat.py` | passing |
| 4 Unusual Database | `servers/unusual_database.py` | passing |
| 5 Mob in the Middle | `servers/mob_in_the_middle.py` | passing |
| 6 Speed Daemon | `servers/speed_daemon.py` | passing |
| 8 Insecure Sockets Layer | `servers/insecure_sockets.py` | passing |
| 9 Job Centre | `servers/job_centre.py` | passing |

Problems 7, 10 and 11 are not written yet (7 is a reliable protocol over UDP, 10 is
a protocol with no public specification, 11 needs their Authority Server).

Observations in problem 6 may arrive out of order; a new observation is compared
with the observation before it and the one after it on the same road, so a late
arrival that creates an over-limit segment still produces a ticket.

## Servers

| Problem | File | Local tests |
| :-- | :-- | :-- |
| 0 Smoke Test | `servers/echo.py` | passing |
| 1 Prime Time | `servers/prime_time.py` | passing |
| 2 Means to an End | `servers/means_to_an_end.py` | passing |
| 3 Budget Chat | `servers/budget_chat.py` | passing |
| 4 Unusual Database | `servers/unusual_database.py` | passing |
| 5 Mob in the Middle | `servers/mob_in_the_middle.py` | passing |
| 6 Speed Daemon | `servers/speed_daemon.py` | passing |
| 8 Insecure Sockets Layer | `servers/insecure_sockets.py` | passing |
| 9 Job Centre | `servers/job_centre.py` | passing |

Problems 7, 10 and 11 are not written yet (7 is a reliable protocol over UDP, 10 is
a protocol with no public specification, 11 needs their Authority Server).

Known limitation in problem 6: `Plate` messages are matched against the most
recent *earlier* observation on the same road. The statement allows observations
to arrive in any order, and a late-arriving earlier observation is not yet
compared against the observation that follows it. The two tests pass because the
earlier observation is sent first.

Each server also runs standalone, e.g. `python3 servers/echo.py`.
