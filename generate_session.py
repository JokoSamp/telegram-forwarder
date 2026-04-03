"""
==============================================================
  GENERATE SESSION STRING
  Jalankan script ini SEKALI di komputer/HP lokal kamu
  untuk mendapatkan SESSION_STRING yang akan dipakai di server
==============================================================

Cara pakai:
  pip install telethon
  python generate_session.py
"""

import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession

# ⚠️ Isi API_ID dan API_HASH kamu di sini (dari https://my.telegram.org)
API_ID   = int(input("Masukkan API_ID kamu: ").strip())
API_HASH = input("Masukkan API_HASH kamu: ").strip()


async def generate():
    print("\n🔐 Menghubungkan ke Telegram...\n")
    async with TelegramClient(StringSession(), API_ID, API_HASH) as client:
        session_string = client.session.save()
        print("\n" + "="*60)
        print("✅ SESSION STRING BERHASIL DIBUAT!")
        print("="*60)
        print("\nSimpan string berikut sebagai environment variable SESSION_STRING di Railway/Render:\n")
        print(session_string)
        print("\n" + "="*60)
        print("⚠️  JANGAN bagikan session string ini ke siapapun!")
        print("="*60 + "\n")

asyncio.run(generate())
