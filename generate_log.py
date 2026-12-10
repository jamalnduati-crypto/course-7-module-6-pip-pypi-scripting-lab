
from datetime import datetime
import requests
import json


def generate_log():
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )

    if response.status_code == 200:
        return response.json()

    return {}


if __name__ == "__main__":
    generate_log()

    try:
        post = fetch_data()

        print("Fetched Post Title:", post.get("title", "No title found"))

        with open("api_data.json", "w") as file:
            json.dump(post, file, indent=4)

        print("API data saved to api_data.json")

    except requests.RequestException as error:
        print("Failed to fetch API data:", error)

