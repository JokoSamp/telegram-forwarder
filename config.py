"""
==============================================================
  KONFIGURASI TELEGRAM FORWARDER BOT
  Edit file ini sesuai kebutuhan kamu
==============================================================
"""

import os

# ─────────────────────────────────────────────
# 1. TELEGRAM API CREDENTIALS
#    Dapatkan dari: https://my.telegram.org
# ─────────────────────────────────────────────
API_ID   = int(os.environ.get("API_ID", "12345678"))       # Ganti dengan API ID kamu
API_HASH = os.environ.get("API_HASH", "abcdef1234567890")  # Ganti dengan API Hash kamu

# Nama file sesi (bebas, jangan diubah setelah login pertama)
SESSION_NAME = os.environ.get("SESSION_NAME", "forwarder_session")


# ─────────────────────────────────────────────
# 2. CHANNEL SUMBER & TUJUAN
#    Bisa pakai username (@namachannel) atau link (https://t.me/namachannel)
#    Pastikan akun kamu sudah JOIN di channel sumber
# ─────────────────────────────────────────────
SOURCE_CHANNELS = [
    os.environ.get("SOURCE_CHANNEL_1", "@channel_sumber_1"),
    # Tambahkan lebih banyak jika perlu:
    # os.environ.get("SOURCE_CHANNEL_2", "@channel_sumber_2"),
]

TARGET_CHANNEL = os.environ.get("TARGET_CHANNEL", "@channel_tujuan_kamu")


# ─────────────────────────────────────────────
# 3. MODIFIKASI TEKS
# ─────────────────────────────────────────────

# --- Watermark ---
# Teks yang ditambahkan di AWAL setiap pesan (kosongkan "" jika tidak mau)
WATERMARK_PREFIX = os.environ.get(
    "WATERMARK_PREFIX",
    "📢 *Info dari channel kami:*"
)

# Teks yang ditambahkan di AKHIR setiap pesan (kosongkan "" jika tidak mau)
WATERMARK_SUFFIX = os.environ.get(
    "WATERMARK_SUFFIX",
    "—\n🔔 Ikuti channel kami: @channel_tujuan_kamu"
)

# --- Ganti Kata ---
# Format: {"kata_lama": "kata_baru"}
# Penggantian bersifat case-insensitive
WORD_REPLACEMENTS = {
    "nama_channel_asli": "nama_channel_kamu",
    "join sekarang":     "cek channel kami",
    # Tambahkan pasangan kata lainnya di sini
}

# --- Hapus Kata/Frasa ---
# Kata atau frasa yang ingin dihapus sepenuhnya dari pesan
WORDS_TO_REMOVE = [
    "t.me/channel_sumber",       # hapus link channel sumber
    "@channel_sumber",           # hapus mention channel sumber
    "#promo",                    # hapus hashtag tertentu
    # Tambahkan kata lain yang ingin dihapus
]


# ─────────────────────────────────────────────
# 4. PENGATURAN LAINNYA
# ─────────────────────────────────────────────

# Ikut teruskan media (foto, video, dokumen)?  True / False
FORWARD_MEDIA = os.environ.get("FORWARD_MEDIA", "true").lower() == "true"

# Hilangkan tag "Forwarded from ..."?  (selalu True karena kita kirim ulang, bukan forward)
SKIP_FORWARDED_TAG = True
