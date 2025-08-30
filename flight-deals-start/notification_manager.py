import os
import smtplib
import ssl
import logging
from typing import List
from twilio.rest import Client


class NotificationManager:
    """Handles SMS, WhatsApp and Email notifications."""

    def __init__(self) -> None:
        self.logger = logging.getLogger("flight_deals")
        self.smtp_address: str = os.environ["EMAIL_PROVIDER_SMTP_ADDRESS"]
        self.email: str = os.environ["MY_EMAIL"]
        self.email_password: str = os.environ["MY_EMAIL_PASSWORD"]
        self.twilio_virtual_number: str = os.environ["TWILIO_VIRTUAL_NUMBER"]
        self.twilio_verified_number: str = os.environ["TWILIO_VERIFIED_NUMBER"]
        self.whatsapp_number: str = os.environ["WHATSAPP_NUMBER"]
        self.client = Client(os.environ["ACCOUNT_SID"], os.environ["AUTH_TOKEN"])

    print("📢 ALERT: Preis unter Threshold – SMS sollte jetzt gesendet werden!")
    
    def send_sms(self, message_body: str) -> None:
        """Send an SMS via Twilio."""
        message = self.client.messages.create(
            from_=self.twilio_virtual_number,
            body=message_body,
            to=self.twilio_verified_number,
        )
        self.logger.info(f"SMS sent (sid={message.sid})")

    def send_whatsapp(self, message_body: str) -> None:
        """Send a WhatsApp message via Twilio sandbox."""
        message = self.client.messages.create(
            from_=f"whatsapp:{self.whatsapp_number}",
            body=message_body,
            to=f"whatsapp:{self.twilio_verified_number}",
        )
        self.logger.info(f"WhatsApp sent (sid={message.sid})")

    def send_emails(self, email_list: List[str], email_body: str) -> None:
        """Send an email to each recipient in email_list."""
        context = ssl.create_default_context()
        with smtplib.SMTP(self.smtp_address) as server:
            server.starttls(context=context)
            server.login(self.email, self.email_password)
            for recipient in email_list:
                server.sendmail(
                    from_addr=self.email,
                    to_addrs=recipient,
                    msg=f"Subject: New Low Price Flight!\n\n{email_body}".encode("utf-8"),
                )
        self.logger.info(f"Emails sent to {len(email_list)} recipient(s).")
