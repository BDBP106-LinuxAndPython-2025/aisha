import time


def measure_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        execution_time = end_time - start_time
        print(f"{func.__name__} executed in {execution_time:.4f} seconds")
        return result

    return wrapper

@measure_time
def slow_function():
    print("Simulating a slow task...")
    time.sleep(2)
    print("Task complete!")



slow_function()
