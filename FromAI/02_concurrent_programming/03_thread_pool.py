from concurrent.futures import ThreadPoolExecutor
import time


def lookup(i):
    time.sleep(0.1)
    return i * 10


with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(lookup, range(6)))

print("Results:", results)
