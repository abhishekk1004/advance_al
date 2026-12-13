"""Multiprocessing synchronization example using a lock."""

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

    print("Counter:", counter.value)
