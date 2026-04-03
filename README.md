# 🤖 Telegram Channel Forwarder Bot

Bot ini secara otomatis meneruskan pesan dari channel Telegram orang lain ke channel milik kamu, lengkap dengan modifikasi teks (watermark + ganti/hapus kata).

---

## 📋 Persiapan Awal (Lakukan Sekali)

### 1. Dapatkan API Telegram
1. Buka https://my.telegram.org
2. Login dengan nomor HP kamu
3. Klik **"API Development Tools"**
4. Isi form (nama app bebas) → klik **Create App**
5. Catat **`api_id`** dan **`api_hash`**

### 2. Generate Session String
> Lakukan di komputer/HP lokal (bukan di server)

```bash
pip install telethon
python generate_session.py
```

Masukkan API_ID, API_HASH, lalu verifikasi nomor HP kamu.
Simpan **SESSION_STRING** yang muncul — ini kunci masuk ke akun Telegram kamu.

⚠️ **JANGAN bagikan SESSION_STRING ke siapapun!**

---

## ⚙️ Konfigurasi

Edit file `config.py` dan sesuaikan:

| Setting | Keterangan |
|---|---|
| `SOURCE_CHANNELS` | Channel sumber (username atau link) |
| `TARGET_CHANNEL` | Channel tujuan milik kamu |
| `WATERMARK_PREFIX` | Teks yang ditambah di AWAL pesan |
| `WATERMARK_SUFFIX` | Teks yang ditambah di AKHIR pesan |
| `WORD_REPLACEMENTS` | Kata yang diganti: `{"lama": "baru"}` |
| `WORDS_TO_REMOVE` | Kata/frasa yang dihapus dari pesan |

---

## 🚀 Deploy ke Railway (GRATIS)

### Langkah-langkah:

1. **Push ke GitHub**
   ```bash
   git init
   git add .
   git commit -m "first commit"
   git remote add origin https://github.com/USERNAME/REPO_NAME.git
   git push -u origin main
   ```

2. **Buat akun Railway**
   - Buka https://railway.app
   - Daftar gratis dengan GitHub

3. **Buat project baru**
   - Klik **New Project** → **Deploy from GitHub Repo**
   - Pilih repo yang baru kamu push

4. **Set Environment Variables**
   Di Railway, buka tab **Variables** dan tambahkan:

   | Key | Value |
   |---|---|
   | `API_ID` | api_id dari my.telegram.org |
   | `API_HASH` | api_hash dari my.telegram.org |
   | `SESSION_STRING` | string dari generate_session.py |
   | `SOURCE_CHANNEL_1` | @username_channel_sumber |
   | `TARGET_CHANNEL` | @username_channel_kamu |
   | `WATERMARK_PREFIX` | 📢 Info terbaru: |
   | `WATERMARK_SUFFIX` | 🔔 Follow: @channel_kamu |

5. **Pastikan pakai Worker** (bukan Web)
   - Di Railway → Settings → Service → ubah start command ke `python bot.py`
   - Atau Railway akan otomatis baca `Procfile`

6. **Deploy!** Railway akan otomatis deploy dan bot berjalan 24 jam.

---

## 🌐 Alternatif: Deploy ke Render (GRATIS)

1. Buka https://render.com → daftar gratis
2. **New** → **Background Worker**
3. Connect GitHub repo
4. **Build Command:** `pip install -r requirements.txt`
5. **Start Command:** `python bot.py`
6. Tambahkan **Environment Variables** sama seperti di atas
7. Klik **Create Background Worker**

---

## 🧪 Jalankan Lokal (untuk testing)

```bash
pip install -r requirements.txt
python bot.py
```

---

## 📁 Struktur File

```
telegram-forwarder/
├── bot.py                # Bot utama
├── config.py             # Konfigurasi
├── generate_session.py   # Script untuk buat session string
├── requirements.txt      # Dependencies Python
├── Procfile              # Untuk Railway
└── README.md             # Panduan ini
```

---

## ❓ FAQ

**Q: Apakah ini aman?**
A: Ya, selama SESSION_STRING tidak dibagikan ke orang lain. Bot berjalan atas nama akun Telegram kamu.

**Q: Apakah bisa diblokir Telegram?**
A: Risiko sangat kecil jika digunakan wajar. Hindari forward terlalu banyak channel sekaligus.

**Q: Bisa forward dari channel private?**
A: Bisa, asalkan akun kamu sudah menjadi member di channel tersebut.

**Q: Bisa forward ke grup juga?**
A: Bisa! Ganti `TARGET_CHANNEL` dengan username atau ID grup kamu.
