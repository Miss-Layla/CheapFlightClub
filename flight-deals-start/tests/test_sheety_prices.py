import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = os.environ["SHEETY_PRICES_ENDPOINT"]
headers = {"Authorization": f"Bearer {os.environ['SHEETY_TOKEN']}"}

response = requests.get(url, headers=headers)
print(response.status_code)
print(response.json())