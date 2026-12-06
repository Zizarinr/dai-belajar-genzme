# DAI — Belajar AI & Chatbot dari Nol

> **Mulai bersama. Belajar bersama. Membangun bersama.**

Repo ini berisi materi, modul, kode contoh, dan ketentuan tugas program bootcamp **DAI** (Darussalam Artificial Intelligence) — Study Club HIMATIF Universitas Darussalam Gontor.

**Target akhir:** *Chatbot FAQ Prodi & HMP Teknik Informatika* — chatbot Telegram yang menjawab pertanyaan umum mahasiswa seputar prodi dan organisasi, menggabungkan pendekatan rule-based dan pemrosesan bahasa alami (NLP).

Program berlangsung **12 minggu** (1× pertemuan/minggu, ±90 menit) dalam tiga fase dengan **sertifikat masing-masing**:

| Fase | Minggu | Fokus | Sertifikat | Status |
|------|:------:|-------|------------|--------|
| **Fase 1 — Fondasi** | 1–6 | Python, dasar NLP, bot Telegram, rule-based FAQ | Certificate of Foundation Completion | 🟢 Berjalan (Modul 01–03) |
| **Fase 2 — Pengembangan Terapan** | 7–9 | Integrasi FAQ ke bot, API NLP/LLM, fallback AI | Certificate of Applied Development | 🔜 Menyusul |
| **Fase 3 — Capstone Project** | 10–12 | Testing, deployment, dokumentasi, presentasi | Certificate of Capstone Completion (*Bootcamp Graduate*) | 🔜 Menyusul |

Setiap folder modul berdiri sendiri, lengkap dengan materi bacaan (MD/PDF/PPTX), contoh kode, latihan bertingkat, dan checkpoint.

---

## Daftar Isi

- [Peta Kurikulum Fase 1](#peta-kurikulum-fase-1)
- [Tugas & Sertifikasi](#tugas--sertifikasi)
- [Alur Belajar](#alur-belajar)
- [Struktur Repo](#struktur-repo)
- [Cara Menggunakan Repo](#cara-menggunakan-repo)
- [Konvensi Penamaan](#konvensi-penamaan)

---

## Peta Kurikulum Fase 1

### Modul yang sudah tersedia

| # | Folder | Topik | Materi | Kode / latihan | Tugas |
|---|--------|-------|--------|----------------|-------|
| 01 | [`01-pengenalan-dai-setup-python`](01-pengenalan-dai-setup-python/README.md) | Pengenalan DAI, roadmap, setup Python & VS Code, program pertama | MD + panduan instalasi | `main.py` | Program perkenalan + jurnal |
| 02 | [`02-pengenalan-ai-python-dasar`](02-pengenalan-ai-python-dasar/README.md) | AI dari nol (AI literacy) + variabel, `input()`, `if-elif-else` | MD, PDF, PPTX | Latihan level 1–4 | Observasi AI + Mini FAQ Bot v1 |
| 03 | [`03-list-dictionary-looping`](03-list-dictionary-looping/README.md) | List, dictionary, looping `for` | MD, PDF | Latihan level 1–4 | Mini FAQ Bot v2 |

### Materi berikutnya (menyusul)

Urutan mengikuti *Modul Bootcamp DAI*. Karena Pertemuan 2–3 dipakai untuk penguatan Python dasar dan AI literacy, nomor minggu disesuaikan pengurus.

| Rencana | Topik | Target akhir pertemuan |
|---------|-------|------------------------|
| Modul 04 | Fungsi & HTTP Request | Fungsi dengan parameter/`return`; ambil data dari 1 API publik (`requests`, JSON) |
| Modul 05 | Pengenalan Chatbot & NLP Dasar | Paham intent, entity, rule-based vs AI-based; diagram alur 3 skenario FAQ |
| Modul 06 | Bot Telegram Dasar | Bot dari BotFather membalas "halo" otomatis (`python-telegram-bot`) |
| Modul 07 | Rule-Based FAQ & Menu | Menu tombol (InlineKeyboard) minimal 5 FAQ |
| Modul 08 | Studi Kasus: Kumpulkan FAQ | Minimal 20 pasang FAQ di spreadsheet/CSV |

---

## Tugas & Sertifikasi

Semua ketentuan Fase 1 ada di folder [`tugas-fase-1-fondasi/`](tugas-fase-1-fondasi/README.md).

| Dokumen | Isi |
|---------|-----|
| [Ringkasan & ketentuan umum](tugas-fase-1-fondasi/README.md) | Alur Fase 1, struktur repository pribadi, template jurnal & README |
| [Tugas mingguan](tugas-fase-1-fondasi/tugas-mingguan.md) | Daftar tugas setiap pertemuan Fase 1 beserta kriteria selesai |
| [Project Fase 1 — Bot FAQ Telegram](tugas-fase-1-fondasi/project-fase-1.md) | Checkpoint akhir Fase 1: bot rule-based + dataset FAQ |
| [Sertifikasi Fase 1](tugas-fase-1-fondasi/sertifikasi.md) | Syarat kelulusan, redaksi sertifikat, checklist penilai |

---

## Alur Belajar

```
Setup & Python ──► AI Literacy + ──► List, Dict ──► Fungsi & ──► Chatbot ──► Bot Telegram ──► Rule-Based ──► Kumpulkan
  pertama           Variabel/If       & Looping       HTTP Req.     & NLP        Dasar           FAQ & Menu      FAQ
   (01)               (02)              (03)            (04)         (05)          (06)             (07)          (08)
                                                                                                                   │
                                                                                                      ★ PROJECT FASE 1
                                                                                                   Bot FAQ Telegram v1
                                                                                                                   │
                                                                                                                   ▼
          🎓 Bootcamp Graduate ◄── Fase 3: Testing, Deploy, Presentasi ◄── Fase 2: Integrasi FAQ + API NLP/LLM
```

Perkembangan bot sepanjang Fase 1:

| Versi | Modul | Kemampuan |
|-------|-------|-----------|
| Mini FAQ Bot v1 | 02 | Kata kunci dengan `if-elif-else`, jawaban ditulis langsung |
| Mini FAQ Bot v2 | 03 | Data FAQ dipisah ke `dictionary` |
| Mini FAQ Bot v3 | 04 | Pencarian FAQ otomatis dengan fungsi + looping |
| Bot FAQ Telegram v1 | 06–08 | Berjalan di Telegram dengan menu dan ≥ 20 FAQ |

---

## Struktur Repo

```
dai-learning-genzme/
├── README.md                              ← kamu di sini (peta kurikulum)
│
├── 01-pengenalan-dai-setup-python/        ← materi P1 + panduan instalasi + main.py
├── 02-pengenalan-ai-python-dasar/         ← AI dari nol + Python dasar (MD/PDF/PPTX)
├── 03-list-dictionary-looping/            ← struktur data & perulangan (MD/PDF)
│
└── tugas-fase-1-fondasi/
    ├── README.md                          ← alur, ketentuan, template jurnal & README
    ├── tugas-mingguan.md
    ├── project-fase-1.md
    └── sertifikasi.md
```

---

## Cara Menggunakan Repo

**Membaca materi**

Mulai dari `README.md` di setiap folder modul (ringkasan + tugas). Materi lengkap ada di file `.md` dengan nama `DAI_Pertemuan_N_...`; file `.pdf` dan `.pptx` adalah versi modul bacaan dan slide.

**Menjalankan kode Python**

1. Pastikan Python terinstal (`python --version`). Lihat [panduan instalasi](01-pengenalan-dai-setup-python/panduan_instalasi_python.md).
2. Buka folder kerja di VS Code.
3. Simpan kode sebagai file `.py`, lalu jalankan: `python nama_file.py`.

Mulai Modul 04 kita memakai library tambahan (`requests`, `python-telegram-bot`). Gunakan **virtual environment** per project agar library tidak saling bentrok (lihat Bagian 4 panduan instalasi).

**Mengerjakan latihan**

Setiap modul punya latihan bertingkat: **Level 1 wajib**, Level 2 target, Level 3–4 tantangan. Kerjakan di repository pribadimu, bukan di repo materi ini.

---

## Konvensi Penamaan

- Folder modul: `NN-topik-kebab-case` — dua digit urutan, huruf kecil, tanpa spasi.
- README modul: selalu `README.md` di dalam folder modul (GitHub merender otomatis).
- Setiap modul menautkan modul sebelum dan sesudahnya pada bagian **Navigasi**.
- Repository pribadi peserta: `dai-learning-<nama>`, dengan folder `week-NN-topik/` untuk setiap pertemuan.
- Repository project: `dai-faq-bot-<nama>` (individu) atau `dai-faq-bot-<kelompok>`.

---

*Dokumen ini adalah peta kurikulum. Untuk penjelasan lengkap setiap topik, buka `README.md` di folder modul yang bersangkutan.*
