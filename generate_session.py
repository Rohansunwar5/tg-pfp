#!/usr/bin/env python3
from telethon.sync import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv
import os

load_dotenv()  # reads /home/ubuntu/tg_pfp/.env if present

API_ID = os.getenv("TG_API_ID")
API_HASH = os.getenv("TG_API_HASH")

if not API_ID or not API_HASH:
    raise SystemExit("Please set TG_API_ID and TG_API_HASH in .env or environment")

API_ID = int(API_ID)

with TelegramClient(StringSession(), API_ID, API_HASH) as client:
    print("\n=== COPY THE FOLLOWING SESSION STRING (KEEP SECRET) ===\n")
    print(client.session.save())
    print("\n=== END ===\n")

