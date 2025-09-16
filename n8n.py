import requests

# Webhook URL
url = 'https://primary-production-0f562.up.railway.app/webhook-test/17556305-8b9a-4e53-9a37-a2166bd9f7b6'

# Data for POST request (adjust according to your needs)
data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "status": "active"
}

# Send POST request
try:
    print("Sending POST request...")
    post_response = requests.post(url, json=data)
    
    # Check if the response status code is 200 (OK)
    if post_response.status_code == 200:
        print("POST request successful!")
    else:
        print(f"POST request failed with status code {post_response.status_code}")
    
    print(f"POST Response Body: {post_response.text}")
except requests.exceptions.RequestException as e:
    print(f"Error sending POST request: {e}")

# Send GET request
try:
    print("\nSending GET request...")
    get_response = requests.get(url)
    
    # Check if the response status code is 200 (OK)
    if get_response.status_code == 200:
        print("GET request successful!")
    else:
        print(f"GET request failed with status code {get_response.status_code}")
    
    print(f"GET Response Body: {get_response.text}")
except requests.exceptions.RequestException as e:
    print(f"Error sending GET request: {e}")
