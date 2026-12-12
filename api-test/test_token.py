import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMDIiLCJ0eXBlIjoiYWNjZXNzIiwiaWF0IjoxNzk3MDU1OTQxLCJleHAiOjE3OTcwNTY4NDF9.Bt6y-MQ4GYappSndWl4m3Qtsbb9RcdlZrzCudF0dMRI"

response = requests.get(
    "http://127.0.0.1:8000/profile",
    headers={
        "Authorization": f"Bearer {token}"
    }
)

print("Status:", response.status_code)
print("Response:", response.json())