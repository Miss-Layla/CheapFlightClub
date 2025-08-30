import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_prices_endpoint():
    url = os.getenv("SHEETY_PRICES_ENDPOINT")
    if not url:
        print("❌ SHEETY_PRICES_ENDPOINT not found in .env")
        return

    print(f"📎 Testing endpoint: {url}")
    try:
        response = requests.get(url)
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Antwort: {response.text[:300]}")
    except Exception as e:
        print(f"❌ Request failed: {e}")

def test_users_endpoint():
    url = os.getenv("SHEETY_USERS_ENDPOINT")
    token = os.getenv("SHEETY_TOKEN")

    if not url or not token:
        print("❌ SHEETY_USERS_ENDPOINT or SHEETY_TOKEN missing")
        return

    headers = {"Authorization": f"Bearer {token}"}
    print(f"📎 Testing endpoint: {url}")
    try:
        response = requests.get(url, headers=headers)
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Antwort: {response.text[:300]}")
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_prices_endpoint()
    print()
    test_users_endpoint()