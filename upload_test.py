import requests
import json
import os

file_path = "large_access_log.log"
api_url = "http://localhost:5000/hdfs/upload"

if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    payload = {
        "path": "/user/logs/large_access_log.log",
        "content": content,
        "overwrite": True
    }
    
    try:
        response = requests.post(api_url, json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print(f"File {file_path} not found.")
