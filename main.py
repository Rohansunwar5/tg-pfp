from fastapi import FastAPI, HTTPException, Query
from telethon import TelegramClient
from telethon.errors import UsernameNotOccupiedError
from telethon.sessions import StringSession
from fastapi.responses import StreamingResponse
from io import BytesIO
import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("TG_API_ID"))
API_HASH = os.getenv("TG_API_HASH")
SESSION_STRING = os.getenv("TG_SESSION_STRING")   # add this in your .env
STATIC_DIR = "static"

# Create static directory if it doesn't exist
os.makedirs(STATIC_DIR, exist_ok=True)

# Use StringSession instead of file session
client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    await client.start()

@app.get("/")
async def home():
    return {"status": "API is running", "endpoints": ["/pfp?username="]}

@app.get("/pfp")
async def get_profile_picture(username: str = Query(..., min_length=3)):
    try:
        user = await client.get_entity(username)
        photos = await client.get_profile_photos(user, limit=1)

        if not photos:
            raise HTTPException(status_code=404, detail="No profile picture found")

        photo = photos[0]
        image_bytes = BytesIO()
        await client.download_media(photo, file=image_bytes)
        image_bytes.seek(0)

        return StreamingResponse(image_bytes, media_type="image/jpeg")

    except UsernameNotOccupiedError:
        raise HTTPException(status_code=404, detail="Username not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

