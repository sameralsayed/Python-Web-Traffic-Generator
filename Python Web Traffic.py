import requests
import time
import random
import threading

def send_requests(url, num_requests=10, delay=1):
    """
    Simulate traffic by sending GET requests to the URL.
    
    Args:
        url (str): Target URL.
        num_requests (int): Number of requests to send.
        delay (float): Base delay between requests (seconds).
    """
    session = requests.Session()  # Reuse connection for efficiency
    headers = {
        'User-Agent': random.choice([
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            # Add more UAs for realism
        ])
    }
    
    for i in range(num_requests):
        try:
            response = session.get(url, headers=headers, timeout=10)
            print(f"Thread {threading.current_thread().name} - Request {i+1}: Status {response.status_code} (Time: {response.elapsed.total_seconds():.2f}s)")
        except requests.RequestException as e:
            print(f"Thread {threading.current_thread().name} - Error in request {i+1}: {e}")
        
        # Random jitter in delay
        sleep_time = delay + random.uniform(0, 2)
        time.sleep(sleep_time)

def generate_traffic(url, num_threads=5, requests_per_thread=10, delay=1):
    """
    Generate concurrent traffic using multiple threads.
    
    Args:
        url (str): Target URL.
        num_threads (int): Number of concurrent threads.
        requests_per_thread (int): Requests per thread.
        delay (float): Delay between requests.
    """
    threads = []
    for i in range(num_threads):
        t = threading.Thread(
            target=send_requests,
            args=(url, requests_per_thread, delay),
            name=f"TrafficThread-{i+1}"
        )
        t.daemon = True  # Allows main thread to exit
        t.start()
        threads.append(t)
    
    # Wait for all threads to complete
    for t in threads:
        t.join()
    
    print(f"Traffic generation to {url} completed with {num_threads} threads.")

# Example usage
if __name__ == "__main__":
    # Use a safe test URL like httpbin (echoes your request)
    target_url = "https://httpbin.org/get"
    
    # Customize these parameters
    generate_traffic(
        url=target_url,
        num_threads=3,          # Low for demo; increase cautiously
        requests_per_thread=5,  # Total: 15 requests
        delay=0.5               # Half-second base delay
    )