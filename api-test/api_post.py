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