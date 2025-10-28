import time


def worker1():
    print("Worker 1 started")
    start = time.time()
    num = 1
    for i in range(100000):
        for j in range(1000):
            num = i * j
    print("Num:", num)
    print("Worker 1 took:", (time.time() - start))


def worker2():
    print("Worker 2 started")
    start = time.time()
    num = 1
    for i in range(100000):
        for j in range(1000):
            num = i * j
    print("Num:", num)
    print("Worker 2 took:", (time.time() - start))
