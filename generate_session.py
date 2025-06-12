from telethon.sync import TelegramClient
import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("TG_API_ID"))
API_HASH = os.getenv("TG_API_HASH")

# The name of the session file that will be created (e.g., session_name.session)
SESSION_NAME = "session_name"

def main():
    with TelegramClient(SESSION_NAME, API_ID, API_HASH) as client:
        print("✅ Session generated and saved as", SESSION_NAME + ".session")

if __name__ == "__main__":
    main()
