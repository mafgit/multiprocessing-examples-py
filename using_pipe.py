import multiprocessing
import random

def workerA(conn):
    conn.send("ASD from worker A")

    msg = conn.recv()
    print('Worker A reads:', msg)

def workerB(conn):
    msg = conn.recv()
    print('Worker B reads:', msg)

    conn.send("DSA from worker B")

if __name__ == '__main__':
    parent_conn, child_conn = multiprocessing.Pipe()

    a = multiprocessing.Process(target=workerA, args=(parent_conn,))
    b = multiprocessing.Process(target=workerB, args=(child_conn,))
    
    a.start()
    b.start()

    a.join()
    b.join()