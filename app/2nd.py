
import time
import urllib.request
import urllib.error
from datetime import datetime


SERVICES = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.docker.com",
]


def check_service(url):
    start_time = time.time()

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "DevOpsHealthMonitor/1.0"}
        )

        with urllib.request.urlopen(request, timeout=5) as response:
            response_time = round(
                (time.time() - start_time) * 1000, 2
            )

            return {
                "url": url,
                "status": "UP",
                "http_code": response.status,
                "response_time": response_time,
            }

    except Exception as error:
        return {
            "url": url,
            "status": "DOWN",
            "error": str(error),
        }


def main():
    print("\n======================================")
    print("      DEVOPS SERVICE HEALTH MONITOR")
    print("======================================")
    print(f"Check time: {datetime.now()}\n")

    for service in SERVICES:
        result = check_service(service)

        print(f"Service: {result['url']}")
        print(f"Status: {result['status']}")

        if result["status"] == "UP":
            print(f"HTTP Code: {result['http_code']}")
            print(f"Response Time: {result['response_time']} ms")
        else:
            print(f"Error: {result['error']}")

        print("--------------------------------------")


if __name__ == "__main__":
    main()
