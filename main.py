# main.py
# File utama untuk menjalankan bot
import os

from bot import bot

# Simpan token di environment variable DISCORD_TOKEN, JANGAN tulis langsung di kode!
TOKEN = os.getenv("DISCORD_TOKEN")

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit(
            "Token belum diatur! Jalankan: set DISCORD_TOKEN=token_kamu (Windows) "
            "atau export DISCORD_TOKEN=token_kamu (Linux/Mac)"
        )
    bot.run(TOKEN)
