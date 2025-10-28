import multiprocessing
import random

def producer(q: multiprocessing.Queue):
    while True:
        q.put(random.randint(1, 10))

def consumer(q: multiprocessing.Queue):
    while True:
        num = q.get()
        print(num)

if __name__ == '__main__':
    q = multiprocessing.Queue(maxsize=1)

    a = multiprocessing.Process(target=producer, args=(q,))
    b = multiprocessing.Process(target=consumer, args=(q,))
    
    a.start()
    b.start()

    a.join()
    b.join()