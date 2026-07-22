# Bot Manajemen Tugas Kelompok 📋

Bot Discord untuk mengelola to-do list dan deadline tugas tim, menggantikan pencatatan manual yang tertimbun di chat.

## Tech Stack
- Python + discord.py
- SQLite (sqlite3, bawaan Python)

## Struktur Proyek
```
├── database.py  → Semua fungsi SQL (Insert, Select, Update, Delete)
├── bot.py       → Logika event Discord dan Slash Commands
└── main.py      → File utama untuk menjalankan bot
```

## Perintah
| Perintah | Fungsi |
|---|---|
| `/start` | Mulai menggunakan bot |
| `/help` | Daftar perintah |
| `/tambah [nama] [deadline]` | Simpan tugas baru |
| `/list` | Tampilkan tugas aktif |
| `/proses [id]` | Tandai sedang dikerjakan |
| `/selesai [id]` | Tandai selesai |
| `/hapus [id]` | Hapus tugas |

## Cara Menjalankan
1. Install library: `pip install -r requirements.txt`
2. Buat bot di [Discord Developer Portal](https://discord.com/developers/applications), salin token
3. Set token:
   - Windows: `set DISCORD_TOKEN=token_kamu`
   - Linux/Mac: `export DISCORD_TOKEN=token_kamu`
4. Jalankan: `python main.py`

## Pembagian Tugas Tim
- **Orang A**: `database.py` (logika database)
- **Orang B**: `bot.py` (logika interface bot)
