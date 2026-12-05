import requests
response = requests.get("http://127.0.0.1:8000/theme",cookies={"theme": "dark"})
print(response.status_code)
print(response.json())