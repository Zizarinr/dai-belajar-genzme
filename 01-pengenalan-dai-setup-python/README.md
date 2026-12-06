# Modul 01 — Pengenalan DAI & Setup Python

**Fase 1 · Fondasi · Pertemuan 1**

> Kita tidak harus sudah pintar untuk memulai. Kita mulai bersama, belajar bersama, dan membangun project bersama.

---

## Tujuan Pembelajaran

Setelah menyelesaikan modul ini, peserta diharapkan mampu:

1. Menjelaskan tujuan DAI Bootcamp dan target project akhirnya.
2. Mengetahui roadmap pembelajaran 12 minggu secara umum.
3. Menyiapkan Python, VS Code, dan ekstensi Python.
4. Membuat dan menjalankan file Python pertama dengan `print()`.
5. Mengetahui cara mencari bantuan ketika menemukan error.
6. Membuat dokumentasi belajar pribadi di GitHub.

---

## Ringkasan Materi

### 1. Apa Itu DAI Bootcamp?

DAI (Darussalam Artificial Intelligence) adalah study club HIMATIF yang belajar pemrograman, chatbot, dan pemanfaatan AI dengan pendekatan **berbasis project**. DAI tidak memiliki mentor tetap, sehingga setiap anggota juga berperan sebagai rekan belajar bagi anggota lain.

**Target akhir:** *Chatbot FAQ Prodi & HMP Teknik Informatika*, yaitu chatbot yang menjawab pertanyaan umum mahasiswa seputar prodi, HMP, jadwal, kegiatan, dan kontak pengurus.

### 2. Mengapa Berbasis Project?

Setiap materi punya hubungan langsung dengan chatbot yang akan dibangun.

| Materi | Penerapan dalam project |
|--------|-------------------------|
| Python dasar | Menulis logika chatbot |
| Variabel & tipe data | Menyimpan pertanyaan dan jawaban |
| Kondisi `if` | Memeriksa pertanyaan pengguna |
| Dictionary | Menyimpan data FAQ |
| Fungsi | Membagi program menjadi bagian yang rapi |
| HTTP Request | Berkomunikasi dengan API |
| Telegram Bot | Antarmuka chatbot |
| Testing | Memastikan jawaban bot sesuai |

### 3. Pola Setiap Pertemuan

1. **Review** materi atau tugas sebelumnya.
2. **Materi inti** dengan bahasa sederhana.
3. **Praktikum** langsung.
4. **Tantangan** berupa modifikasi kecil.
5. **Checkpoint** pemahaman.
6. **Dokumentasi** proses belajar di GitHub.

### 4. Tools yang Dibutuhkan

| Tools | Fungsi |
|-------|--------|
| Python | Bahasa pemrograman utama |
| Visual Studio Code | Code editor |
| Ekstensi Python (VS Code) | Menjalankan dan mengenali kode Python |
| GitHub | Menyimpan kode dan jurnal belajar |
| Akun Telegram | Dipakai mulai materi bot Telegram |

Panduan instalasi lengkap untuk Windows, macOS, dan Linux (termasuk *virtual environment*) ada di [`panduan_instalasi_python.md`](panduan_instalasi_python.md).

### 5. Program Pertama

Cek instalasi Python di Terminal/PowerShell:

```bash
python --version
# jika tidak berhasil:
py --version
```

Buat file `hello_dai.py`:

```python
print("Hello, DAI!")
print("Saya siap belajar Python.")
print("Kami akan membangun chatbot bersama.")
```

Jalankan:

```bash
python hello_dai.py
```

Yang perlu dipahami:

- `print()` adalah fungsi untuk menampilkan sesuatu ke layar.
- Teks di dalam tanda kutip disebut **string**.
- Python menjalankan perintah **dari atas ke bawah**.

### 6. Belajar Tanpa Mentor

**Saat menemukan error:** baca pesan error → periksa baris yang disebut → cek salah ketik → jalankan ulang → diskusikan → cari di dokumentasi resmi.

**Saat bertanya,** jangan hanya bilang "kodenya error". Sertakan: apa yang ingin dilakukan, kode yang dijalankan, pesan error, dan apa yang sudah dicoba.

**Saat memakai AI atau referensi,** pastikan bisa menjawab: apa fungsi kode ini, mengapa diperlukan, dan apa yang terjadi jika diubah.

---

## File di Folder Ini

| File | Keterangan |
|------|------------|
| `DAI_Pertemuan_1_Pengenalan_dan_Setup.md` | Materi lengkap pertemuan 1 (arah DAI, roadmap, praktikum, jurnal) |
| `panduan_instalasi_python.md` | Instalasi Python via `pyenv` untuk Windows/macOS/Linux dan workflow `venv` |
| `main.py` | Contoh program pertama (`print("hello world!")`) |
| `.venv/`, `.git/` | Environment dan repository latihan pribadi, bukan bagian materi |

---

## Praktik & Tugas

1. Pastikan Python dan VS Code dapat digunakan.
2. **Tantangan 1 — Perkenalan pribadi:** buat program yang menampilkan nama, prodi, alasan ikut DAI, dan harapan setelah bootcamp.
3. **Tantangan 2:** ubah teks output agar sesuai dirimu, lalu jelaskan bagian mana yang diubah.
4. **Tantangan 3 — Baca kode teman:** berpasangan, saling jelaskan file yang dibuat, fungsi yang dipakai, output, dan kendala.
5. Upload ke GitHub dengan struktur:

```
dai-learning-<nama>/
├── README.md
└── week-01-setup/
    ├── hello_dai.py
    └── journal.md
```

Template `journal.md` ada di [Tugas Fase 1](../tugas-fase-1-fondasi/README.md#template-jurnal-mingguan).

---

## Checkpoint Pemahaman

- [ ] Menjelaskan tujuan DAI Bootcamp dan target project-nya.
- [ ] Mengetahui roadmap pembelajaran secara umum.
- [ ] Memeriksa instalasi Python.
- [ ] Membuat dan menjalankan file Python dengan `print()`.
- [ ] Memodifikasi program pertama.
- [ ] Mengetahui cara bertanya yang jelas ketika error.
- [ ] Membuat jurnal belajar singkat di GitHub.

---

## Referensi

- [The Python Tutorial](https://docs.python.org/3/tutorial/) — dokumentasi resmi
- [W3Schools Python](https://www.w3schools.com/python/)
- [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| — (awal kurikulum) | [Modul 02 — Pengenalan AI & Python Dasar](../02-pengenalan-ai-python-dasar/README.md) |
