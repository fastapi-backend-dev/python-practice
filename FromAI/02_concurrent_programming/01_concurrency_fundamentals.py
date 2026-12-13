import time


def job(name):
    time.sleep(0.2)
    return f"Done: {name}"


start = time.perf_counter()
print([job("A"), job("B"), job("C")])
end = time.perf_counter()
diff = end - start
print(f"Finished in {diff:.3f} seconds")


# Here we are using time.perf_counter() to measure the time taken to execute the job function for three different inputs ("A", "B", and "C").
# The job function simulates a task that takes 0.2 seconds to complete by using time.sleep(0.2).
# After executing the jobs, we print the results and the total time taken to complete all jobs.
# It is different from time.time() as it provides a higher resolution timer, which is more suitable for measuring short durations.
