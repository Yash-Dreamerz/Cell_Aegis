from dotenv import load_dotenv
import os
import requests
import time

# Telegram Bot Alert Reminder

load_dotenv()

def send_alert(Alert_Message):
    token = os.getenv("Telegram_Bot_Token")
    chat_id = os.getenv("Telegram_Bot_Chat_ID")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    
    payload = {
        "chat_id": chat_id,
        "text": Alert_Message
    }

    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Telegram Error: {e}")
        time.sleep(2)