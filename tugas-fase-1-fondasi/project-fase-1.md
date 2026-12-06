# Project Fase 1 — Bot FAQ Telegram v1

**Fase 1 Fondasi · Materi: Modul 01–08**

> Checkpoint Fase 1: bot Telegram dasar harus benar-benar berjalan sebelum lanjut — ini fondasi teknis yang dipakai sampai akhir program.

---

## Studi Kasus

Bangun **versi pertama Chatbot FAQ Prodi & HMP Teknik Informatika** di Telegram. Bot menjawab pertanyaan umum mahasiswa memakai pendekatan **rule-based** (menu dan kata kunci), dengan data FAQ yang dikumpulkan sendiri.

Bot ini akan dikembangkan pada Fase 2 (integrasi data + fallback AI) dan Fase 3 (testing + deployment), jadi rapikan sejak awal.

Repository: `dai-faq-bot-<nama>` (individu) atau `dai-faq-bot-<kelompok>` (jika pengurus menetapkan kerja kelompok).

---

## Ketentuan Wajib

Semua poin di bawah harus terpenuhi agar project bisa dinilai.

### A. Data FAQ

- [ ] Minimal **20 pasang** pertanyaan–jawaban yang **relevan** dengan prodi/HMP (hasil wawancara atau survei singkat).
- [ ] FAQ dikelompokkan ke minimal **3 kategori** (misalnya: akademik, jadwal & kegiatan, organisasi).
- [ ] Data disimpan di spreadsheet/CSV **dan** di kode dalam bentuk `dictionary` (atau dimuat dari file).
- [ ] Jawaban faktual (jadwal, kontak) sudah dicek ke sumber resmi, bukan karangan.

### B. Logika Python

- [ ] Data FAQ **terpisah** dari logika program (tidak ditulis di dalam rantai `if-elif`).
- [ ] Ada minimal **satu fungsi** buatan sendiri, misalnya `cari_jawaban(pertanyaan)`.
- [ ] Pencarian kata kunci memakai **looping** pada dictionary FAQ.
- [ ] Input pengguna dinormalisasi dengan `.lower()` (dan `.strip()` bila perlu).
- [ ] Ada **jawaban default** yang sopan jika pertanyaan tidak dikenali, berisi petunjuk cara bertanya atau kontak pengurus.

### C. Bot Telegram

- [ ] Bot dibuat melalui **BotFather** dan berjalan dengan `python-telegram-bot`.
- [ ] Perintah `/start` menampilkan sapaan dan cara memakai bot.
- [ ] Perintah `/help` menampilkan daftar kategori atau contoh pertanyaan.
- [ ] **Menu tombol** (InlineKeyboard) minimal **5 pilihan** FAQ yang membalas jawaban sesuai.
- [ ] Bot menjawab **ketikan bebas** memakai pencocokan kata kunci.

### D. Keamanan & GitHub

- [ ] Token bot **tidak** ada di kode atau repository; dibaca dari `.env` dan `.env` masuk `.gitignore`.
- [ ] Ada `.env.example` dan `requirements.txt`.
- [ ] Repository **Public** dengan minimal **5 commit** bermakna.
- [ ] Struktur folder rapi:

```
dai-faq-bot-nama/
├── bot.py
├── faq.py              ← dictionary FAQ (atau data/faq.csv)
├── data/
│   └── faq.csv
├── requirements.txt
├── .env.example
├── .gitignore
├── screenshots/
└── README.md
```

### E. Dokumentasi & Demo

- [ ] `README.md` mengikuti [template project](README.md#template-readme-project).
- [ ] Screenshot percakapan (menu + ketikan bebas + jawaban default) di folder `screenshots/`.
- [ ] Demo langsung atau video singkat (≤ 3 menit) bot dijalankan dan menjawab pertanyaan.

---

## Usulan Rubrik Penilaian

Rubrik ini dipakai untuk umpan balik dan predikat; syarat sertifikat tetap mengikuti [sertifikasi.md](sertifikasi.md).

| Aspek | Bobot | Skor penuh jika… |
|-------|:-----:|------------------|
| Kualitas data FAQ | 20 | ≥ 20 FAQ relevan, berkategori, jawaban akurat dan jelas |
| Logika Python | 20 | Data terpisah dari logika, ada fungsi, pencarian dengan looping, jawaban default |
| Bot Telegram | 25 | `/start`, `/help`, menu ≥ 5 pilihan, ketikan bebas, berjalan tanpa error |
| Keamanan & GitHub | 10 | Token aman di `.env`, struktur rapi, ≥ 5 commit bermakna |
| README & dokumentasi | 10 | Lengkap sesuai template, ada cara menambah FAQ |
| Demo & pemahaman | 15 | Bot berjalan saat demo, peserta mampu menjelaskan alur kodenya |
| **Total** | **100** | |

### Verifikasi Pemahaman

1. Tunjukkan alur ketika pengguna mengetik pertanyaan bebas sampai bot membalas.
2. Bagaimana cara menambah satu FAQ baru tanpa mengubah logika program?
3. Mengapa token bot tidak boleh di-push ke GitHub?
4. Apa yang terjadi jika pertanyaan tidak cocok dengan kata kunci mana pun?

---

## Nilai Tambah (Opsional)

- Menu bertingkat: kategori → daftar pertanyaan.
- FAQ dimuat dari file CSV/JSON, bukan ditulis di kode.
- Satu pertanyaan memiliki beberapa kata kunci sinonim (misalnya "jadwal", "kapan", "tanggal").
- Mencatat pertanyaan yang tidak terjawab ke file untuk bahan FAQ berikutnya.

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| [Tugas Mingguan](tugas-mingguan.md) | [Sertifikasi Fase 1](sertifikasi.md) |
