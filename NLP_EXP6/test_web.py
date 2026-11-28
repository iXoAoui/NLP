import requests

url = "http://127.0.0.1:5000/generate"
payload = {"description": "写一个Python函数，计算斐波那契数列的第n项"}
response = requests.post(url, json=payload)
print(response.json()['code'])