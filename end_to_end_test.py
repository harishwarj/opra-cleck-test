import requests
import json

# The URL of your accijusticeai-dev Node.js application's endpoint
# This should point to the route that forwards requests (e.g., /api/webhook/send-to-agent)
# NOTE: If you are running the Node.js app locally, use http://localhost:5002
# If it's deployed, use the appropriate URL.
NODE_APP_URL = "http://localhost:5002/api/webhook/send-to-agent" 

# The path to the sample PDF you want to upload
# IMPORTANT: Make sure this PDF file is in the same folder as this script
pdf_path = "opra-Willingboro Township-ClerkWillingboro Township-09-15-2025.pdf"

# The data for the form fields
form_data = {
    "clerk_email": "harishwar.ds.ai@gmail.com"
}

# This is a placeholder for the authentication token the Node.js app expects.
# You may need to get a real token by logging into your accijusticeai-dev app.
headers = {
    "Authorization": "Bearer YOUR_AUTH_TOKEN_HERE"
}

# Open the file and send the request
try:
    with open(pdf_path, "rb") as pdf_file:
        file_payload = {
            "file": (pdf_path, pdf_file, "application/pdf")
        }

        print(f"Sending POST request to Node.js app at {NODE_APP_URL}...")
        
        # This sends the request to the Node.js backend
        response = requests.post(url=NODE_APP_URL, headers=headers, data=form_data, files=file_payload)

        print(f"Status Code: {response.status_code}")
        print("Final Response from Python Agent (via Node.js):")
        try:
            print(response.json())
        except json.JSONDecodeError:
            print(response.text)

except FileNotFoundError:
    print(f"--- ERROR: File Not Found ---")
    print(f"Could not find the file: '{pdf_path}'.")
except requests.exceptions.ConnectionError:
    print(f"--- ERROR: Connection Failed ---")
    print("Could not connect to the Node.js server. Is the 'npm run dev' server running?")