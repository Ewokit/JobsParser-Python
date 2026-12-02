api_response = [
    {"id": 101, "username": "alex_qa", "status": "active", "role": "admin"},
    {"id": 102, "username": "maria_dev", "status": "banned", "role": "user"},
    {"id": 103, "username": "ivan_pm", "status": "active", "role": "user"},
]

for item in api_response:
  if item["status"] == "active":
    print(item["username"])