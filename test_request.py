# Author: Melike Ergün
# Project: SE445 HW2 Lead Capture

import requests
import json

url = "http://localhost:5000/webhook"
payload = {
    "name": "melike ergün",
    "email": "ergun.melike@student.atili.edu.tr",
    "message": "Hello, I am interested in your AI Automation course."
}
headers = {
    "Content-Type": "application/json"
}

print(f"Sending POST request to {url}...")
print(f"Payload: {json.dumps(payload, indent=2)}")

try:
    response = requests.post(url, json=payload)
    print("\n--- RESPONSE ---")
    print("Status Code:", response.status_code)
    try:
        print("Response JSON:")
        print(json.dumps(response.json(), indent=2))
    except ValueError:
        print("Response Text:")
        print(response.text)
except requests.exceptions.ConnectionError:
    print("\n[ERROR] Could not connect to the webhook. Make sure hw2_workflow.py is running on port 5000!")
