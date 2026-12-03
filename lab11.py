# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
        #   1. helper coroutine: await a tiny sleep (so tasks can interleave), return n * 2
    #   2. build one coroutine per number
    #   3. await asyncio.gather(*coros); it returns results in input order
    async def double(n: int) -> int:
        await asyncio.sleep(0)
        return n * 2

    return list(await asyncio.gather(*[double(n) for n in numbers]))


async def fastest(jobs):
    # Outline:
        #   1. helper coroutine: sleep for `delay`, then return its label
    #   2. start every job at once as a task
    #   3. as_completed yields them in FINISH order, so the first one is the winner
    #   4. cancel the rest so nothing keeps running, then return the winner
    async def run(label: str, delay: float) -> str:
        await asyncio.sleep(delay)
        return label

    if not jobs:
        return None
    tasks = [asyncio.create_task(run(label, delay)) for label, delay in jobs]
    for finished in asyncio.as_completed(tasks):
        winner: str = await finished
        for t in tasks:
            t.cancel()
        return winner


def echo_once(host, port, message):
    # Outline:
        #   1. create a TCP socket (AF_INET, SOCK_STREAM)
    #   2. connect to (host, port)
    #   3. sendall the message encoded to bytes
    #   4. recv the reply bytes
    #   5. decode to str and return (the `with` block closes the socket)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode("utf-8"))
        reply: bytes = sock.recv(4096)
    return reply.decode("utf-8")



def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
