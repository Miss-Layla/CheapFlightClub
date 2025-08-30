# ✈️ Cheap Flight

## 1. Project Overview

**Cheap Flight** is a Python automation tool that tracks cheap flight offers and notifies registered users via SMS and Email when prices drop below a defined threshold.  
Users can sign up via a shared Google Form – once registered, they’ll automatically receive alerts for all destinations tracked by the system.

⚠️ For demonstration purposes, the flight data is based on the Amadeus sandbox API and test Google Sheets via Sheety.  
API usage is limited to demo keys – flight results and request counts may be restricted.

## 2. Why This Project?

Searching for flight deals manually is slow and inefficient – especially when prices fluctuate daily.  
This project automates the entire process, making it ideal for:

- Digital nomads & travelers looking for cheap flights  
- Developers learning API integration & messaging automation  
- Anyone interested in modular, real-world Python automation

## 3. Features

- Fetches cities & target prices from a Google Sheet (Sheety API)  
- Uses Amadeus API to find the cheapest flights (direct and indirect)  
- Compares prices and checks for cheaper options  
- Sends low-price alerts via **SMS** (Twilio API)  
- Optional support for **WhatsApp** alerts (via Twilio sandbox – currently disabled)  
- Stores users' emails securely in `.env` and on Sheety  
- Logging & rate limiting included  
- Clean, modular architecture across multiple files

## 4. Tech Stack

- **Language:** Python 3.11+  
- **APIs:** Amadeus API, Twilio API, Sheety API, SMTP  
- **Libraries:**  
  - `requests` – API communication  
  - `twilio` – SMS / WhatsApp messaging  
  - `smtplib` – Email notifications  
  - `dotenv` – Environment variable handling  
  - `logging` – Debug & monitoring  


## 5. Installation

```bash
git clone https://github.com/your-username/flight-deals-notifier
cd flight-deals-notifier
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```
## 6. Required .env variables

**Amadeus API**
AMA_API_KEY=your_amadeus_key
AMA_SECRET=your_amadeus_secret

**Twilio**
ACCOUNT_SID=your_twilio_sid
AUTH_TOKEN=your_twilio_auth_token
TWILIO_VIRTUAL_NUMBER=your_twilio_number
TWILIO_VERIFIED_NUMBER=your_verified_number
WHATSAPP_NUMBER=your_twilio_whatsapp_number  / Optional, only if WhatsApp enabled

**Email**
MY_EMAIL=your_email@gmail.com
MY_EMAIL_PASSWORD=your_app_password
EMAIL_PROVIDER_SMTP_ADDRESS=smtp.gmail.com

**Sheety**
SHEETY_TOKEN=your_sheety_token
SHEETY_PRICES_ENDPOINT=https://api.sheety.co/.../prices
SHEETY_USERS_ENDPOINT=https://api.sheety.co/.../users

## 7. Usage

Run the program from the root directory:

```
bash
python main.py
This will:

Load your city list from the Sheety Google Sheet

Update missing IATA codes via Amadeus API

Search for the cheapest flights (direct & indirect)

Compare prices to your defined threshold

Send notifications via SMS and EMail to all registered users

Log all activity to the console for debugging

Optional (Advanced):
You can manually enable send_whatsapp() in main.py to switch from SMS to WhatsApp alerts (Twilio sandbox required).
```

## 8. Project Structure

├── main.py                   # Entry point: ties everything together
├── flight_search.py          # Handles Amadeus API token, IATA search & flight offers
├── flight_data.py            # Filters and returns cheapest flights
├── data_manager.py           # Communicates with Sheety (Google Sheets)
├── notification_manager.py   # Sends SMS, WhatsApp and email alerts
├── requirements.txt
├── .env.example
├── tests/                    # Modular tests (pytest-ready)
│   └── test_build_data.py    # Data transformation test
│   └── test_notification.py  # SMS & email sending test (test mode)
└── README.md

Each component is modularized for readability, testing, and reusability.

## 9. Clean Modular Python Code
All scraping, API handling, notifications, and data processing are cleanly separated across dedicated modules.
This improves:

-Readability
-Maintainability
-Testability
-Reusability

## 10. Structure Image

![STRUCTURE.png](screenshots/STRUCTURE.png)

## 11. Learning Highlights

**This project demonstrates:**
✔️ Practical use of multi-API workflows
✔️ Integration of email & SMS automation
✔️ Clean environment handling with .env
✔️ Modular architecture in Python
✔️ Dynamic data processing from Google Sheets
✔️ Fallback logic for indirect flights if direct ones fail
✔️ Logging & exception handling for better debugging
✔️ Structured tests/ folder with modular, pytest-ready logic
✔️ Optional WhatsApp integration (via Twilio sandbox)

## 12. Optional Extension Ideas
Add an interactive CLI prompt:
"How would you like to receive alerts? (1) SMS (2) WhatsApp"
→ Based on input, call send_sms() or send_whatsapp()

Schedule daily searches with cron or APScheduler
Add automated CI tests for deployments
Choose your own destinations

## 13. License


This project is licensed under the [MIT License](./LICENSE) – see the LICENSE file for details.


Link google forms for users

https://forms.gle/LhxumTNYEG8merURA

