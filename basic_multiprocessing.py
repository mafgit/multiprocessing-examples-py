import multiprocessing
from basic_workers import worker1, worker2
import time

if __name__ == "__main__":
    start = time.time()
    p1 = multiprocessing.Process(target=worker1)
    p2 = multiprocessing.Process(target=worker2)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Total execution time:", (time.time() - start))
