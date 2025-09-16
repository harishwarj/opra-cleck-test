import requests
import json

# The PUBLIC URL from ngrok pointing directly to your Python agent
API_URL = "https://9c388b6cfaea.ngrok-free.app/generate-and-send-opra/"

# The path to the sample PDF you want to upload
# IMPORTANT: Make sure this PDF file is in the same folder as this script
pdf_path = "opra-Willingboro Township-ClerkWillingboro Township-09-15-2025.pdf"

# The data for the form fields
form_data = {
    "clerk_email": "harishwar.ds.ai@gmail.com"
}

# Open the file and send the request
try:
    with open(pdf_path, "rb") as pdf_file:
        file_payload = {
            "file": (pdf_path, pdf_file, "application/pdf")
        }

        print(f"Sending POST request directly to Python agent at {API_URL}...")
        
        response = requests.post(url=API_URL, data=form_data, files=file_payload)

        print(f"Status Code: {response.status_code}")
        print("Server Response:")
        try:
            print(response.json())
        except json.JSONDecodeError:
            print(response.text)

except FileNotFoundError:
    print(f"--- ERROR: File Not Found ---")
    print(f"Could not find the file: '{pdf_path}'.")
except requests.exceptions.ConnectionError:
    print(f"--- ERROR: Connection Failed ---")
    print("Could not connect. Is your ngrok tunnel and FastAPI server running?")