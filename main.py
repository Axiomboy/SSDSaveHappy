import gc
import psutil
import os
import time

def show_memory_usage():
    process = psutil.Process(os.getpid())
    mem_mb = process.memory_info().rss / (1024 * 1024)
    print(f"Current memory usage: {mem_mb:.2f} MB")

def free_memory():
    gc.collect()  # Force garbage collection
    print("Garbage collection complete. Memory freed.")

if __name__ == "__main__":
    print("Memory Saver Started")
    while True:
        show_memory_usage()
        free_memory()
        time.sleep(10)  # Check every 10 seconds
