import time
from basic_workers import worker1, worker2

# sequential:
if __name__ == "__main__":
    start = time.time()
    worker1()
    worker2()
    print("Total execution time:", (time.time() - start))
