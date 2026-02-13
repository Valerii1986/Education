import requests

url = "https://gw-site.base.com.pin-up.dev/api/v1/cms/variables/list"

headers = {
    "device": "spa",
    "Content-Type": "application/json",
    "Accept": "application/json",
    "project": "casino",
    "language":"ru"
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.json())



payload = {"title": "New post", "body": "Content", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
print(response.status_code)        # 201
print(response.json())             # New resource data