import os
from dotenv import load_dotenv
from notification_manager import NotificationManager


# 🔧 .env laden
load_dotenv()


# 🧪 Testdaten
sms_body = "✈️ TESTALARM: Günstiger Flug entdeckt! Nur CHF 99.- von ZRH nach CDG."
email_subject = "✈️ TEST: Flugangebot verfügbar"
email_body = (
"Hallo Jayla,\n\n"
"Dies ist ein Test der Benachrichtigungsfunktion deines Projekts.\n"
"Stelle sicher, dass du diese Nachricht als Beweis bekommst, dass alles korrekt konfiguriert ist.\n\n"
"Ziel: Zürich → Paris\n"
"Preis: CHF 99.-\n\n"
"Gruss,\nDein Flight Deals Notifier ✈️"
)
test_recipients = [os.getenv("TO_MAIL")]


# 📤 Notifikationstest starten
notifier = NotificationManager()


# SMS-Test
print("📲 Sende Test-SMS...")
notifier.send_sms(sms_body)


# E-Mail-Test
print("📧 Sende Test-Mail...")
email_body_full = f"Subject: {email_subject}\n\n{email_body}"
notifier.send_emails(test_recipients, email_body_full)


# WhatsApp-Test (falls gewünscht)
# print("📲 Sende WhatsApp...")
# notifier.send_whatsapp(sms_body)


print("✅ Benachrichtigungstest abgeschlossen.")