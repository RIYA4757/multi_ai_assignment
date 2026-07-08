import time

def start():
    return time.perf_counter()

def stop(start):
    return round(time.perf_counter() - start, 2)