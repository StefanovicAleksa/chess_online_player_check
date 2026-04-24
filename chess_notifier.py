import requests
import smtplib
import time
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

# Load local .env file if it exists
load_dotenv()

# --- CONFIGURATION ---
TARGET_USERNAME = os.getenv('CHESS_USERNAME')
MY_EMAIL = os.getenv('EMAIL_ADDRESS')
MY_PASSWORD = os.getenv('EMAIL_PASSWORD')

def send_email(username):
    msg = MIMEText(f"Hey! {username} is online on Chess.com!")
    msg['Subject'] = f"♟️ {username} is Online!"
    msg['From'] = MY_EMAIL
    msg['To'] = MY_EMAIL

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(MY_EMAIL, MY_PASSWORD)
            server.sendmail(MY_EMAIL, MY_EMAIL, msg.as_string())
        print("Success: Notification sent.")
    except Exception as e:
        print(f"Error sending email: {e}")

def check_status():
    if not TARGET_USERNAME:
        print("Error: CHESS_USERNAME not found in environment.")
        return False
        
    url = f"https://api.chess.com/pub/player/{TARGET_USERNAME}"
    headers = {'User-Agent': 'ChessOnlineBot/1.0'}
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            last_online = data.get('last_online', 0)
            now = int(time.time())

            # Check if active in the last 10 minutes
            if (now - last_online) < 600:
                return True
        else:
            print(f"API Error {response.status_code} for {TARGET_USERNAME}")
    except Exception as e:
        print(f"Connection Error: {e}")
    return False

if __name__ == "__main__":
    print(f"Checking status for: {TARGET_USERNAME}...")
    if check_status():
        send_email(TARGET_USERNAME)
    else:
        print(f"{TARGET_USERNAME} is currently offline.")