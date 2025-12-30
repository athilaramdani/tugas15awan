import requests
import concurrent.futures
import time
from collections import Counter

URL = "http://localhost/api"
TOTAL_REQUESTS = 100
CONCURRENT_THREADS = 10

def fetch_url(i):
    try:
        response = requests.get(URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data.get('instanceId', 'Unknown')
        else:
            return f"Error: {response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    print(f"Starting Load Test: {TOTAL_REQUESTS} requests with {CONCURRENT_THREADS} threads...")
    start_time = time.time()
    
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENT_THREADS) as executor:
        futures = [executor.submit(fetch_url, i) for i in range(TOTAL_REQUESTS)]
        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())

    duration = time.time() - start_time
    print(f"\nTest Completed in {duration:.2f} seconds")
    
    print("\nResponse Distribution (Instance ID : Count):")
    stats = Counter(results)
    for instance, count in stats.items():
        print(f"{instance}: {count}")

    print("\nIf you see multiple Instance IDs, the Load Balancer is working!")

if __name__ == "__main__":
    main()
