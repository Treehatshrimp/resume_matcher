
import requests
import os
from dotenv import load_dotenv

# Load credentials
load_dotenv()

api_key = os.getenv("USAJOBS_API_KEY")
email = os.getenv("USAJOBS_EMAIL")

# USAJOBS API endpoint
url = "https://data.usajobs.gov/api/search"

# Authentication headers
headers = {
    "Host": "data.usajobs.gov",
    "User-Agent": email,
    "Authorization-Key": api_key
}

# Simple search request
params = {
    "Keyword": "Software Engineer",
    "ResultsPerPage": 1
}

print("API key loaded:", bool(api_key))
print("Email loaded:", bool(email))

try:
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=20
    )

    print("\nStatus code:", response.status_code)
    print("Response:", response.text[:1000])

    if response.status_code == 200:
        print("\nSUCCESS! USAJOBS API authentication works.")
    else:
        print("\nAPI request was unsuccessful.")

except requests.exceptions.RequestException as error:
    print("Request error:", error)
