import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=(3, 10)
    )

    response.raise_for_status()

    data = response.json()
    print(data["name"])

except requests.exceptions.Timeout:
    print("Server took too long to respond!")

except requests.exceptions.ConnectionError:
    print("Connection failed!")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)