import requests

BASE="http://127.0.0.1:5000/"

data = [
    {"name":"I want to", "likes":100, "views":2000},
    {"name":"Make my", "likes":150, "views":2500},
    {"name":"Own API", "likes":200, "views":3000},
]

for i in range(len(data)):
    req = requests.put(BASE + "video/" + str(i), json=data[i])
    print(req.json())

response = requests.get(BASE + "video/2")
print(response.json())

response = requests.patch(BASE + "video/2", json={"name":"Own REST API"})
print(response.json())

response = requests.get(BASE + "video/2")
print(response.json())

response = requests.get(BASE + "videos")
print(response.json())

# response = requests.delete(BASE + "video/0")
# print(response)
