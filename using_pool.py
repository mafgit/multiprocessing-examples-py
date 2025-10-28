import multiprocessing


def worker(a: int):
    sum = 0
    for i in range(a):
        for j in range(a):
            for k in range(a):
                sum += i * j * k
    return sum

if __name__ == "__main__":
    with multiprocessing.Pool(2) as p:
        results = p.map(worker, [100, 200, 300, 400])
        # use starmap for multi-parameter functions
        print(results)