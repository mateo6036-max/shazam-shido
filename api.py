from fastapi import FastAPI, UploadFile, File
import requests
import os
from dotenv import load_dotenv
from deep_translator import GoogleTranslator

load_dotenv()

app = FastAPI()

API_TOKEN = os.getenv("AUDD_API_TOKEN")


@app.post("/recognize")
async def recognize_song(file: UploadFile = File(...)):

    audio_data = await file.read()

    response = requests.post(
        "https://api.audd.io/",
        data={
            "api_token": API_TOKEN,
            "return": "spotify"
        },
        files={
            "file": ("song.mp3", audio_data)
        }
    )

    data = response.json()

    result = data["result"]

    artist = result["artist"]
    title = result["title"]

    # limpiar titulo
    title = title.split("(")[0]
    title = title.split("-")[0]
    title = title.strip()

    # buscar letra
    lyrics_response = requests.get(
        "https://lrclib.net/api/get",
        params={
            "artist_name": artist,
            "track_name": title
        }
    )

    lyrics_data = lyrics_response.json()

    lyrics = lyrics_data.get("plainLyrics", "No se encontró letra.")

    # traducir
    translated = GoogleTranslator(
        source='auto',
        target='es'
    ).translate(lyrics[:1000])

    return {
        "title": title,
        "artist": artist,
        "lyrics": lyrics,
        "translation": translated
    }