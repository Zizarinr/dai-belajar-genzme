# Tugas & Sertifikasi — Fase 1 Fondasi

**DAI Bootcamp · Study Club HIMATIF**

> Project besar dimulai dari program kecil yang berhasil kita pahami.

Folder ini berisi seluruh ketentuan tugas untuk menyelesaikan **Fase 1: Fondasi** dan memperoleh **Certificate of Foundation Completion**. Fase 2 (Pengembangan Terapan) dan Fase 3 (Capstone) memiliki tugas dan sertifikat terpisah.

---

## Alur Fase 1

```
Pertemuan 1–3 ─────► Pertemuan 4–5 ─────► Pertemuan 6–8 ─────► Project Fase 1 ─────► Sertifikat Fase 1
Python dasar,          Fungsi, HTTP,         Bot Telegram,          Bot FAQ Telegram v1     Foundation
AI literacy,           Chatbot & NLP         menu FAQ,              + dataset ≥ 20 FAQ      Completion
struktur data                                kumpulkan FAQ
```

| Dokumen | Isi | Output |
|---------|-----|--------|
| [`tugas-mingguan.md`](tugas-mingguan.md) | Tugas setiap pertemuan Fase 1 | Kode + `journal.md` per minggu di repository pribadi |
| [`project-fase-1.md`](project-fase-1.md) | Checkpoint akhir Fase 1 | **Bot FAQ Telegram v1** yang berjalan + dataset FAQ |
| [`sertifikasi.md`](sertifikasi.md) | Syarat kelulusan & redaksi sertifikat | Certificate of Foundation Completion |

---

## Ketentuan Umum

1. **Satu repository pribadi** untuk seluruh tugas mingguan: `dai-learning-<nama>` (Public).
2. **Satu folder per minggu**: `week-01-setup/`, `week-02-python-dasar/`, `week-03-struktur-data/`, dst.
3. **Setiap minggu wajib ada `journal.md`** sesuai template di bawah. Jurnal tidak harus sempurna — yang penting jujur dan menunjukkan proses.
4. **Penggunaan AI diperbolehkan** sebagai alat bantu belajar, tetapi peserta **wajib mampu menjelaskan setiap baris kode** yang dikumpulkan.
5. **Jangan menyalin mentah-mentah** kode contoh atau pekerjaan teman. Modifikasi dan jelaskan bagian yang kamu ubah.
6. **Jangan pernah meng-commit token bot Telegram atau API key.** Simpan di file `.env` dan masukkan `.env` ke `.gitignore`.
7. **Saling bantu.** DAI tidak punya mentor tetap; membantu teman menyelesaikan error adalah bagian dari proses belajar.

---

## Struktur Repository Pribadi

```
dai-learning-<nama>/
├── README.md                  ← profil singkat + daftar isi minggu
├── week-01-setup/
│   ├── hello_dai.py
│   └── journal.md
├── week-02-python-dasar/
│   ├── ai-observation.md
│   ├── ai_profile.py
│   ├── mini_faq_bot_v1.py
│   └── journal.md
├── week-03-struktur-data/
│   ├── mini_faq_bot_v2.py
│   └── journal.md
└── ...
```

Gunakan pesan commit yang jelas, misalnya `feat: mini faq bot v2 dengan dictionary`, bukan `update` atau `asdf`.

---

## Template Jurnal Mingguan

```markdown
# Journal Week NN

## Identitas
- Nama:
- Tanggal:

## Materi yang Dipelajari
- ...

## Hasil Praktikum
- Level yang diselesaikan: 1 / 2 / 3 / 4
- Program yang dibuat:

## Kendala
Tuliskan kendala yang dialami (sertakan pesan error jika ada).

## Solusi
Tuliskan langkah yang dilakukan untuk mengatasi kendala.

## Hal yang Saya Pahami
...

## Hal yang Belum Saya Pahami
...

## Refleksi
Apa hal baru yang saya pelajari minggu ini?
```

---

## Template README Project

Dipakai untuk repository **Project Fase 1** (`dai-faq-bot-<nama>`).

```markdown
# Nama Bot

Dikumpulkan untuk: Project Fase 1 — DAI Bootcamp
Nama / Kelompok: ...
NIM: ...

## Deskripsi
Penjelasan singkat bot ini (2–4 kalimat).

## Fitur
- ...

## Teknologi
- Python, python-telegram-bot, ...

## Struktur Folder
(tuliskan struktur folder)

## Cara Menjalankan
1. Clone repository.
2. Buat virtual environment dan `pip install -r requirements.txt`.
3. Salin `.env.example` menjadi `.env`, isi `BOT_TOKEN`.
4. Jalankan `python bot.py`.

## Data FAQ
Lokasi file FAQ dan cara menambah/mengubah pertanyaan.

## Screenshot
![Percakapan](screenshots/chat.png)

## Konsep yang Diterapkan
Jelaskan dengan bahasa sendiri: dictionary FAQ, fungsi pencarian, handler, menu, dll.

## Kendala & Solusi
| Kendala | Solusi |
|---------|--------|
| ... | ... |
```

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| [Peta Kurikulum](../README.md) | [Tugas Mingguan](tugas-mingguan.md) |
