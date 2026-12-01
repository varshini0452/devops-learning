
#!/usr/bin/env python3

import requests
import subprocess


def get_api_data():
    url = "https://jsonplaceholder.typicode.com/users/1"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()


def run_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    return result.stdout.strip()


def main():
    try:
        user = get_api_data()

        hostname = run_command(["hostname"])
        uptime = run_command(["uptime", "-p"])
        disk = run_command(["df", "-h", "/"])

        print("\n======= SYSTEM INFORMATION REPORT =======\n")

        print("API Information")
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['address']['city']}")

        print("\nLinux System Information")
        print(f"Hostname: {hostname}")
        print(f"Uptime: {uptime}")
        print("\nDisk Usage:")
        print(disk)

        print("\n======================================")

    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")

    except subprocess.CalledProcessError as error:
        print(f"Command failed: {error}")


if __name__ == "__main__":
    main()
