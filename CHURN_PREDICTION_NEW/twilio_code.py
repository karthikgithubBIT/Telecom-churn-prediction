from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

def send_sms(user, text, name):

    sid = os.getenv(f"{user}_SID")
    token = os.getenv(f"{user}_TOKEN")
    from_number = os.getenv(f"{user}_FROM")
    to_number = os.getenv(f"{user}_TO")

    if not all([sid, token, from_number, to_number]):
        raise ValueError(f"Missing Twilio credentials for {user}")

    client = Client(sid, token)

    message = client.messages.create(
        to=to_number,
        from_=from_number,
        body=f"Hi {name}, Offer Provided {text}"
    )

    return message.sid