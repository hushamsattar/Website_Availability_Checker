# Website Availability Checker

import requests
import time
from datetime import datetime

# List of services to monitor
services = [
    "https://www.google.com",
    "https://www.github.com",
]

CHECK_INTERVAL = 10  # seconds


def check_service(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return True, response.status_code
        else:
            return False, response.status_code
    # In case of other issues like DNS failure or a timeout
    except requests.RequestException:
        return False, None


def monitor():
    print("Starting Availability Monitor...\n")

    while True:
        print(f"\n--- Check at {datetime.now()} ---")

        for service in services:
            status, code = check_service(service)

            if status:
                print(f"[UP] {service} (HTTP {code})")
            else:
                print(f"[DOWN] {service}")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    monitor()

