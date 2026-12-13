import asyncio


async def fetch(name):
    await asyncio.sleep(0.2)
    return f"Fetched {name}"


async def main():
    result = await asyncio.gather(fetch("A"), fetch("B"), fetch("C"))
    print(result)


if __name__ == "__main__":
    asyncio.run(main())


# asyncio.gather() is a function that allows you to run multiple asynchronous tasks concurrently.
# It takes in multiple awaitable objects (like coroutines) and runs them concurrently,
# returning a list of results once all the tasks are completed. In the provided code snippet,
# asyncio.gather() is used to run three fetch() coroutines concurrently,
# allowing them to execute in parallel and return their results as a list.

# If you forget await before asyncio.gather() or asyncio.run(), the program will not wait for the asynchronous tasks to complete,
# and you may not get the expected results. The await keyword is necessary to pause the execution of the main()
# coroutine until all the tasks are finished, ensuring that you receive the final results.
