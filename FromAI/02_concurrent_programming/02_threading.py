import threading
import time


def fetch(data):
    time.sleep(0.2)
    print(f"Fetched data: {data}")


threads = [
    threading.Thread(target=fetch, args=(i,)) for i in range(5)
]

for t in threads:
    t.start()

for t in threads:
    t.join()


print("All threads have completed.")
