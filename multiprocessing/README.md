# Multiprocessing and Synchronization

Multiprocessing runs independent tasks in separate operating-system processes. It is useful when a program is limited by CPU work and can be divided into independent units.

## CPU-bound vs I/O-bound tasks

A **CPU-bound** task spends most of its time executing instructions: arithmetic, model fitting, compression, image processing, or large data transformations.

An **I/O-bound** task spends most of its time waiting: network responses, disk reads, database requests, or API calls.

| Task | Typical bottleneck | Python approach |
|---|---|---|
| CPU-bound | Processor | Processes, native libraries, or parallel native extensions |
| I/O-bound | Waiting for external resources | Threads, `asyncio`, or a mixed approach |

## Why data crunching and image processing use processes

In standard CPython, one thread cannot execute Python bytecode for multiple threads at the same time because of the Global Interpreter Lock (GIL). Separate processes have separate interpreters and GILs, so they can run Python CPU work concurrently on multiple CPU cores.

Data crunching and image processing are often CPU-bound and can be partitioned:

- Rows or columns of a table can be processed separately.
- Image pixels or tiles can be transformed independently.
- Different files or video frames can go to different workers.
- Aggregation and statistical operations can run on separate partitions.

Processes are not automatically faster. Their extra cost includes startup, memory duplication, serialization, and communication. Multiprocessing is beneficial when work per task is large enough to offset process overhead.

For example, `numpy`, image libraries, databases, and native compression code may release the GIL or use native parallelism. A library-level solution can therefore be faster than manually creating many Python processes.

## Process coordination

Processes do not share ordinary Python variables automatically. Values must be passed through queues, pipes, shared memory, or returned by worker processes.

```python
from multiprocessing import Pool


def square(value):
    return value * value


if __name__ == "__main__":
    with Pool() as pool:
        results = pool.map(square, range(8))
    print(results)
```

On Windows and macOS systems that use the spawn method, multiprocessing code that starts workers must be guarded by `if __name__ == "__main__":`.

## Synchronization

Synchronization is the process of coordinating multiple processes or threads so that shared work does not happen in an invalid or unintended order.

It may coordinate:

- Access to a shared resource.
- Ordering of dependent operations.
- Completion before a final result is used.
- One producer supplying work to one or more consumers.

Examples include locks, queues, semaphores, events, and barriers. Coordination prevents race conditions, but excessive synchronization can serialize work and reduce parallel speedup.

## Shared state example

A lock ensures that an increment is protected from interleaved access:

```python
from multiprocessing import Lock, Process, Value


def increment(counter, lock, count):
    for _ in range(count):
        with lock:
            counter.value += 1


if __name__ == "__main__":
    counter = Value("i", 0)
    lock = Lock()
    processes = [
        Process(target=increment, args=(counter, lock, 1000))
        for _ in range(4)
    ]
    for process in processes:
        process.start()
    for process in processes:
        process.join()
    print(counter.value)
```

For this example, a queue or partitioned result is often more efficient than frequent locking.

## When not to use multiprocessing

Do not assume process parallelism is suitable when:

- Tasks are tiny or wait mostly for I/O.
- Each worker repeatedly updates shared state.
- The data is expensive to transfer between processes.
- The same operation is already parallelized internally by a native library.
- Memory is limited.

## Practical design

1. Measure before optimizing.
2. Choose independent tasks or partitions.
3. Minimize data copied between processes.
4. Use queues or process pools rather than ad hoc shared variables.
5. Use synchronization only around the shared resource or ordering point.
6. Guard worker startup with the main-module condition.
