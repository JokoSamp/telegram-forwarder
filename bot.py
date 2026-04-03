"""
Telegram Channel Forwarder Bot
Meneruskan pesan dari channel sumber ke channel tujuan dengan modifikasi teks.
Mendukung StringSession untuk deploy ke Railway/Render.
"""

import asyncio
import logging
import os
import re
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from telethon.tl.types import MessageMediaPhoto, MessageMediaDocument
from config import (
    API_ID, API_HASH, SESSION_NAME,
    SOURCE_CHANNELS, TARGET_CHANNEL,
    WATERMARK_PREFIX, WATERMARK_SUFFIX,
    WORD_REPLACEMENTS, WORDS_TO_REMOVE,
    FORWARD_MEDIA, SKIP_FORWARDED_TAG
)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)


def modify_text(original_text: str) -> str:
    """
    Modifikasi teks pesan:
    1. Hapus kata-kata tertentu
    2. Ganti kata-kata tertentu
    3. Tambahkan watermark di awal dan/atau akhir
    """
    if not original_text:
        return original_text

    text = original_text

    # 1. Hapus kata-kata tertentu (case-insensitive)
    for word in WORDS_TO_REMOVE:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        text = pattern.sub("", text)

    # 2. Ganti kata-kata tertentu
    for old_word, new_word in WORD_REPLACEMENTS.items():
        pattern = re.compile(re.escape(old_word), re.IGNORECASE)
        text = pattern.sub(new_word, text)

    # Bersihkan spasi berlebih akibat penghapusan kata
    text = re.sub(r"  +", " ", text).strip()
    text = re.sub(r"\n{3,}", "\n\n", text)

    # 3. Tambahkan watermark
    parts = []
    if WATERMARK_PREFIX:
        parts.append(WATERMARK_PREFIX)
    parts.append(text)
    if WATERMARK_SUFFIX:
        parts.append(WATERMARK_SUFFIX)

    return "\n\n".join(parts) if text else text


async def main():
    logger.info("🚀 Memulai Telegram Forwarder Bot...")

    # Gunakan StringSession jika tersedia (untuk server), fallback ke file session
    session_string = os.environ.get("SESSION_STRING", "")
    session = StringSession(session_string) if session_string else SESSION_NAME

    client = TelegramClient(session, API_ID, API_HASH)
    await client.start()

    me = await client.get_me()
    logger.info(f"✅ Login sebagai: {me.first_name} (@{me.username})")

    # Resolve channel tujuan
    target = await client.get_entity(TARGET_CHANNEL)
    logger.info(f"📢 Channel tujuan: {getattr(target, 'title', TARGET_CHANNEL)}")

    # Resolve channel sumber
    source_entities = []
    for ch in SOURCE_CHANNELS:
        try:
            entity = await client.get_entity(ch)
            source_entities.append(entity)
            logger.info(f"📡 Memantau channel: {getattr(entity, 'title', ch)}")
        except Exception as e:
            logger.error(f"❌ Gagal resolve channel '{ch}': {e}")

    if not source_entities:
        logger.error("Tidak ada channel sumber yang valid. Bot berhenti.")
        return

    source_ids = [e.id for e in source_entities]

    @client.on(events.NewMessage(chats=source_ids))
    async def handler(event):
        try:
            message = event.message
            original_text = message.text or message.message or ""

            logger.info(f"📩 Pesan baru dari chat_id={event.chat_id}: {original_text[:60]}...")

            modified_text = modify_text(original_text)

            # Kirim pesan ke channel tujuan
            if FORWARD_MEDIA and message.media:
                # Kirim dengan media (foto/dokumen)
                if isinstance(message.media, (MessageMediaPhoto, MessageMediaDocument)):
                    await client.send_message(
                        target,
                        message=modified_text,
                        file=message.media,
                        link_preview=False
                    )
                else:
                    await client.send_message(
                        target,
                        message=modified_text,
                        link_preview=False
                    )
            else:
                if modified_text:
                    await client.send_message(
                        target,
                        message=modified_text,
                        link_preview=False
                    )

            logger.info(f"✅ Pesan berhasil diteruskan ke {getattr(target, 'title', TARGET_CHANNEL)}")

        except Exception as e:
            logger.error(f"❌ Error saat meneruskan pesan: {e}")

    logger.info("🎧 Bot aktif dan memantau channel sumber... (Ctrl+C untuk berhenti)")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
