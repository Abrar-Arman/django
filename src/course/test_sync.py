import time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

URL = "http://127.0.0.1:8000/sync-test/"

def send(i):
    start = time.time()
    requests.get(URL)
    print(f"Request {i} done in {time.time() - start:.2f}s")

def main():
    start = time.time()
    total_requests = 20
    max_concurrent = 4  # only 4 threads at a time

    with ThreadPoolExecutor(max_workers=max_concurrent) as executor:
        futures = [executor.submit(send, i) for i in range(total_requests)]
        for future in as_completed(futures):
            pass  # just wait for all to complete

    print("Total time:", time.time() - start)

if __name__ == "__main__":
    main()

