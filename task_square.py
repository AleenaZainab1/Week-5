from multiprocessing import Pool, cpu_count
import time

def square(x):
    return x * x

if __name__ == "__main__":
    N = 5_000_000
    data = list(range(N))
    procs = cpu_count()
    print(f"Cores: {procs}, N: {N:,}")

    # single-process
    t0 = time.time()
    single = list(map(square, data))
    t1 = time.time()
    print(f"Single-process time: {t1 - t0:.2f}s")

    # multiprocessing
    t2 = time.time()
    with Pool(processes=procs) as pool:
        multi = pool.map(square, data, chunksize=10_000)
    t3 = time.time()
    print(f"Multiprocessing (Pool.map) time: {t3 - t2:.2f}s")

    print("Check:", single[:5], multi[:5])
