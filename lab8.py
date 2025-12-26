import time
import sys

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Время выполнения {func.__name__}: {end_time - start_time:.4f} секунд")
        return result
    return wrapper

def log(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        with open("log.txt", "a") as log_file:
            log_file.write(f"Функция: {func.__name__}\n")
            log_file.write(f"Аргументы: {args}, {kwargs}\n")
            log_file.write(f"Результат: {result}\n\n")
        return result
    return wrapper

def memory_usage(func):
    def wrapper(*args, **kwargs):
        start_memory = sys.getsizeof(args) + sys.getsizeof(kwargs)
        result = func(*args, **kwargs)
        end_memory = sys.getsizeof(result)
        total_memory = end_memory - start_memory
        print(f"Использовано памяти в функции {func.__name__}: {total_memory} байт")
        return result
    return wrapper

@timer
@log
@memory_usage
def func(n):
    return sum(i*2 for i in range(n))

func(10**6)