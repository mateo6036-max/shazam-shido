import requests
import os
from dotenv import load_dotenv
from deep_translator import GoogleTranslator

load_dotenv()

API_TOKEN = os.getenv("AUDD_API_TOKEN")

with open("song.mp3", "rb") as audio_file:
    response = requests.post(
        "https://api.audd.io/",
        data={
            "api_token": API_TOKEN,
            "return": "apple_music,spotify"
        },
        files={
            "file": audio_file
        }
    )

data = response.json()

result = data["result"]

print("\n🎵 Canción encontrada:\n")

print("Titulo:", result["title"])
print("Artista:", result["artist"])
print("Album:", result["album"])

artist = result["artist"]
title = result["title"]

# limpiar titulo
title = title.split("(")[0]
title = title.split("-")[0]
title = title.strip()

print("\nBuscando letra de:")
print("Artist:", artist)
print("Title:", title)

lyrics_response = requests.get(
    "https://lrclib.net/api/get",
    params={
        "artist_name": artist,
        "track_name": title
    }
)

lyrics_data = lyrics_response.json()

print("\n📝 LETRA:\n")

if "plainLyrics" in lyrics_data:
    lyrics = lyrics_data["plainLyrics"][:1000]

print(lyrics)

translated = GoogleTranslator(
    source='auto',
    target='es'
).translate(lyrics)

print("\n🌎 TRADUCCIÓN:\n")

print(translated)
print("\nSpotify:")
print(result["spotify"]["external_urls"]["spotify"])

