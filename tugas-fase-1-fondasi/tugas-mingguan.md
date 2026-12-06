# Tugas Mingguan — Fase 1 Fondasi

**DAI Bootcamp · Materi: Modul 01–08**

> Tugas mingguan bukan untuk mencari yang paling cepat, tetapi untuk memastikan setiap anggota memahami prosesnya.

Semua tugas dikumpulkan di repository pribadi `dai-learning-<nama>`, satu folder per minggu, masing-masing dengan `journal.md`. Sebuah tugas dianggap **terkumpul** jika minimal **Level 1 (wajib)** selesai dan jurnal terisi.

---

## Ringkasan

| Pertemuan | Modul | Folder | Wajib (Level 1) | Target / Tantangan | Status materi |
|:---------:|-------|--------|-----------------|--------------------|:-------------:|
| 1 | [01 — Pengenalan DAI & Setup](../01-pengenalan-dai-setup-python/README.md) | `week-01-setup/` | `hello_dai.py` perkenalan pribadi | Baca & jelaskan kode teman | ✅ |
| 2 | [02 — AI & Python Dasar](../02-pengenalan-ai-python-dasar/README.md) | `week-02-python-dasar/` | `ai-observation.md` + AI Profile | AI Classifier, Eligibility Checker, Mini FAQ Bot v1 | ✅ |
| 3 | [03 — List, Dictionary & Looping](../03-list-dictionary-looping/README.md) | `week-03-struktur-data/` | List 5 data + looping | Mini FAQ Bot v2, FAQ Explorer | ✅ |
| 4 | 04 — Fungsi & HTTP Request | `week-04-fungsi-api/` | Script ambil data dari 1 API publik | Mini FAQ Bot v3 (pencarian dengan fungsi + looping) | 🔜 |
| 5 | 05 — Chatbot & NLP Dasar | `week-05-chatbot-nlp/` | Diagram alur 3 skenario FAQ | Daftar intent & contoh kalimat | 🔜 |
| 6 | 06 — Bot Telegram Dasar | `week-06-telegram-bot/` | Bot membalas "halo" otomatis | Perintah `/start` dan `/help` | 🔜 |
| 7 | 07 — Rule-Based FAQ & Menu | `week-07-faq-menu/` | Menu FAQ dengan 5 pilihan | Pencocokan kata kunci untuk ketikan bebas | 🔜 |
| 8 | 08 — Kumpulkan FAQ | `week-08-data-faq/` | ≥ 20 pasang FAQ di spreadsheet/CSV | FAQ dikelompokkan per kategori | 🔜 |

Rincian tugas yang ditandai 🔜 akan diperbarui bersamaan dengan rilis modulnya.

---

## Rincian Tugas yang Sudah Tersedia

### Pertemuan 1 — `week-01-setup/`

- [ ] `hello_dai.py` menampilkan nama, prodi, alasan ikut DAI, dan harapan.
- [ ] Output diubah sesuai diri sendiri (bukan salinan contoh).
- [ ] `journal.md` terisi.
- [ ] Repository `dai-learning-<nama>` sudah dibuat dan di-push.

### Pertemuan 2 — `week-02-python-dasar/`

- [ ] `ai-observation.md`: tiga contoh teknologi AI (nama, masalah yang dibantu, input, output, manfaat, keterbatasan) + refleksi.
- [ ] **Level 1** `ai_profile.py`: minta nama, umur, alasan belajar AI, lalu tampilkan kembali.
- [ ] **Level 2** `ai_classifier.py`: jenis AI `teks` / `gambar` / `suara` dengan `if-elif-else`.
- [ ] **Level 3** `eligibility_checker.py`: umur dengan `int()` dan operator perbandingan.
- [ ] **Level 4** `mini_faq_bot_v1.py`: minimal tiga kata kunci, memakai `.lower()` dan `in`.
- [ ] `journal.md` terisi.

### Pertemuan 3 — `week-03-struktur-data/`

- [ ] **Level 1**: list berisi minimal 5 data, ditampilkan dengan `for`.
- [ ] **Level 2**: dictionary berisi minimal 5 FAQ, semua key-value ditampilkan dengan looping.
- [ ] **Level 3** `mini_faq_bot_v2.py`: FAQ di dictionary + `input()` + `.lower()` + `if-elif-else`.
- [ ] **Level 4**: FAQ Explorer bernomor dengan `enumerate()`; *challenge* menu 3 pilihan.
- [ ] `journal.md` terisi.

---

## Verifikasi Pemahaman

Pada sesi review, pengurus atau teman dapat meminta peserta menjelaskan kodenya, misalnya:

1. Mengapa `input()` angka perlu dibungkus `int()`?
2. Tunjukkan bagian kode yang menentukan jawaban bot. Apa yang terjadi jika semua kondisi salah?
3. Mengapa FAQ lebih rapi disimpan di dictionary?
4. Bagian mana yang kamu ubah dari contoh, dan mengapa?

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| [Ringkasan Tugas Fase 1](README.md) | [Project Fase 1](project-fase-1.md) |
