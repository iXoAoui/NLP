import requests
import csv

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()

with open("posts.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["userId", "id", "title"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for item in data:
        writer.writerow({
            "userId": item["userId"],
            "id": item["id"],
            "title": item["title"]
        })

print(f"保存成功，共保存{len(data)}条记录")
