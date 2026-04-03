import time
import random
from instagrapi import Client

# ===== CONFIG =====
USERNAME = "x__dark_sukoon__x"    # Your Instagram username
PASSWORD = "SUKOON90"            # Your Instagram password

# Paste your LONG group thread IDs here after running the script once
GROUP_IDS = [
    "340282366841710301281176139181424857492"
]

# Messages to send
MESSAGES = [
    "ujjawal akki ki mkb dost !",
    "ujjawal ki mkc me khanjar "
]

# Delay between messages (in seconds)
DELAYS = [600, 900, 1200]  # 10 min, 15 min, 20 min

SESSION_FILE = "session.json"

# ===== LOGIN =====
def login_instagram():
    cl = Client()
    try:
        cl.load_settings(SESSION_FILE)
        cl.login(USERNAME, PASSWORD)
        cl.get_timeline_feed()
        print("✅ Logged in using saved session.")
    except Exception:
        print("🔑 Logging in fresh...")
        cl.login(USERNAME, PASSWORD)
        cl.dump_settings(SESSION_FILE)
        print("✅ Session saved.")
    return cl

# ===== MAIN LOOP =====
def main():
    cl = login_instagram()

    # First, list all your groups so you can get the correct IDs
    print("\n📌 Your available groups:")
    threads = cl.direct_threads()
    for t in threads:
        if len(t.users) > 1:
            usernames = [u.username for u in t.users]
            print(f"Group ID: {t.id} -> Members: {usernames}")

    if not GROUP_IDS:
        print("\n❌ Please copy the correct Group IDs from above into GROUP_IDS list.")
        return

    sent = 0
    while True:
        for group_id in GROUP_IDS:
            message = random.choice(MESSAGES)
            delay = random.choice(DELAYS)
            try:
                cl.direct_send(message, thread_ids=[group_id])
                sent += 1
                print(f"📩 Sent to {group_id}: {message}")
            except Exception as e:
                print(f"⚠️ Error sending to {group_id}: {e}")
            print(f"⏳ Waiting {delay} seconds...")
            time.sleep(delay)

if __name__ == "__main__":
    main()
