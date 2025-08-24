
import os, requests
from django.conf import settings
def send_sms(to_number: str, message: str):
    provider = getattr(settings, "SMS_PROVIDER", "twilio")
    if provider == "twilio":
        from twilio.rest import Client
        acc = os.getenv("TWILIO_ACCOUNT_SID"); tok = os.getenv("TWILIO_AUTH_TOKEN"); sender = os.getenv("TWILIO_FROM_NUMBER")
        if not all([acc, tok, sender]): raise RuntimeError("Missing Twilio env vars.")
        Client(acc, tok).messages.create(to=to_number, from_=sender, body=message)
    elif provider == "clickatell":
        key = os.getenv("CLICKATELL_API_KEY")
        if not key: raise RuntimeError("Missing Clickatell API key.")
        requests.post("https://platform.clickatell.com/messages/http/send", params={"apiKey": key, "to": to_number, "content": message}, timeout=20)
    else:
        raise ValueError("Unsupported SMS provider")
