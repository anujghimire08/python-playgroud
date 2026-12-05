import requests, json

url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "SpinZone",
    "body": "Table tennis equipment",
    "userId": 1,
    "isAvailable": True
}
try: 
  response = requests.post(url,json=data,timeout=10)
  response.raise_for_status()
  print(response.status_code)
  print(response.json())
except requests.exceptions.RequestException as error: 
  print(f"API Failed: {error}")

response = requests.post(
    "http://127.0.0.1:8000/products",
    json={
        "name": "Butterfly Timo Boll",
        "price": 4500,
        "stock": 10
    }
)
print(response.status_code)
print(response.json())