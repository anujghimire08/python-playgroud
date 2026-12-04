import requests

token = "faskjdbdksagdkjashudgsah"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    "https://api.example.com/orders",
    headers=headers,
    timeout=10
)

print(response.status_code)