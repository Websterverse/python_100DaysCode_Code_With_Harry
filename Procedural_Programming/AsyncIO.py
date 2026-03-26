# asyncio in Python is a library that lets you write concurrent code using async/await syntax.
#  It allows you to run tasks asynchronously, which is useful for things like network calls,
#  I/O operations, or other tasks that can run concurrently without blocking the main program.

# 🔹 Basic Concept
# Synchronous code: runs one task at a time
# Asynchronous code: can start a task, move on to the next one, and wait for results later

# Python’s asyncio helps you do non-blocking concurrency.\


# 🔹 Keywords
# | Keyword         | Meaning                                      |
# | --------------- | -------------------------------------------- |
# | `async`         | Defines an asynchronous function (coroutine) |
# | `await`         | Waits for a coroutine to finish              |
# | `asyncio.run()` | Runs an async function from synchronous code |


# asyncio.gather() runs multiple coroutines concurrently

# 🔹 Real-life Use Cases
# Making multiple HTTP requests at the same time
# Reading/writing files concurrently
# Chatbots, servers, or real-time applications
# Games or GUI apps that need background tasks

# 🔹 Key Notes
# AsyncIO is single-threaded, but runs multiple tasks concurrently
# Not all functions are async; only I/O-heavy tasks benefit
# Avoid using time.sleep() in async code; use await asyncio.sleep()


import asyncio

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} finished")
    return name

async def main():
    results = await asyncio.gather(
        task("Task 1", 2),
        task("Task 2", 1),
        task("Task 3", 3)
    )
    print("Results:", results)

asyncio.run(main())