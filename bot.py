import time
import random
from instagrapi import Client

# 🔐 LOGIN DETAILS
USERNAME = "v3r0nica_01"
PASSWORD = "Dracu420"

# 📩 TARGET GROUP/USER IDS
TARGET_IDS = [115393296521081]  # put your group or user id here

# 💬 MESSAGES LIST
MESSAGES = [
    "Hello 👋",
    "How are you?",
    "Stay active 🔥",
    "This is auto message 🤖"
]

# ⏱️ DELAY SETTINGS (in seconds)
MIN_DELAY = 60      # 1 min
MAX_DELAY = 180     # 3 min


def login():
    cl = Client()
    cl.login(USERNAME, PASSWORD)
    print("✅ Logged in successfully")
    return cl


def send_messages(cl):
    while True:
        try:
            msg = random.choice(MESSAGES)
            for thread_id in TARGET_IDS:
                cl.direct_send(msg, [thread_id])
                print(f"📩 Sent: {msg}")

            delay = random.randint(MIN_DELAY, MAX_DELAY)
            print(f"⏳ Sleeping for {delay} seconds...\n")
            time.sleep(delay)

        except Exception as e:
            print("❌ Error:", e)
            print("🔁 Retrying in 60 seconds...")
            time.sleep(60)


if __name__ == "__main__":
    client = login()
    send_messages(client)
