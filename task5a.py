import threading
import requests
import time

# List of URLs (example ke liye)
urls = [
    "https://www.example.com",
    "https://httpbin.org/get",
    "https://httpbin.org/delay/2",  
    "https://www.python.org",
    "https://www.wikipedia.org"
]

# File lock (multiple threads ek hi file ko access karenge)
lock = threading.Lock()

def download_and_save(url, filename="output.txt"):
    try:
        response = requests.get(url)
        data = f"URL: {url}\nStatus: {response.status_code}\n\n"
        # Thread-safe writing
        with lock:
            with open(filename, "a", encoding="utf-8") as f:
                f.write(data)
    except Exception as e:
        with lock:
            with open(filename, "a", encoding="utf-8") as f:
                f.write(f"URL: {url}\nError: {e}\n\n")

def main():
    threads = []
    start = time.time()

    # File clear kar lo
    open("output.txt", "w").close()

    # Start threads
    for url in urls:
        t = threading.Thread(target=download_and_save, args=(url,))
        threads.append(t)
        t.start()

    # Wait for all threads
    for t in threads:
        t.join()

    end = time.time()
    print(f"Total time: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
