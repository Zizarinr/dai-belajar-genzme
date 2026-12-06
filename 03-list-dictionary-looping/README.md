# Modul 03 — List, Dictionary, Looping & Data CSV

**Fase 1 · Fondasi · Pertemuan 3**

> Dari menyimpan satu data menjadi mengelola banyak data — lalu menyimpannya di file agar FAQ bisa ditambah tanpa mengubah kode.

---

## Tujuan Pembelajaran

Setelah menyelesaikan modul ini, peserta diharapkan mampu:

1. Menjelaskan mengapa program membutuhkan struktur data.
2. Membuat, mengakses, dan mengubah `list`.
3. Memahami `dictionary` sebagai pasangan key-value.
4. Melakukan perulangan dengan `for` pada list dan dictionary.
5. Mengembangkan Mini FAQ Bot v1 menjadi v2 dengan dictionary.
6. Membaca dan menulis file CSV, lalu mengisi dictionary FAQ dari file.
7. Mengenal JSON sebagai format data alternatif.

---

## Ringkasan Materi

### 1. Masalah Mini FAQ Bot v1

Jika FAQ bertambah menjadi 20, 50, atau 100 pertanyaan, rantai `if-elif` akan sangat panjang dan sulit dikelola. Kita butuh cara menyimpan banyak data dengan rapi.

### 2. List

```python
buah = ["apel", "mangga", "jeruk"]

print(buah[0])          # apel — index dimulai dari 0
buah[1] = "pisang"      # mengubah isi
buah.append("anggur")   # menambah di akhir
buah.remove("apel")     # menghapus berdasarkan nilai
print(len(buah))        # jumlah item
```

### 3. Dictionary

Menyimpan data dalam bentuk **key → value**, seperti kamus.

```python
mahasiswa = {
    "nama": "Budi",
    "umur": 20,
    "jurusan": "Teknik Informatika"
}

print(mahasiswa["nama"])      # mengambil value lewat key
mahasiswa["umur"] = 21        # mengubah
mahasiswa["angkatan"] = 2025  # menambah key baru
```

Dictionary sangat cocok untuk FAQ:

```python
faq = {
    "dai": "Study club yang mempelajari Artificial Intelligence.",
    "python": "Bahasa pemrograman yang kita gunakan.",
    "ai": "Artificial Intelligence."
}

print(faq["dai"])
```

### 4. Looping dengan `for`

```python
for i in range(5):
    print("Halo")

buah = ["apel", "mangga", "jeruk"]
for item in buah:          # "untuk setiap item di buah..."
    print(item)

for key in faq:            # looping dictionary menghasilkan key
    print(key, "→", faq[key])
```

### 5. Mini FAQ Bot v2

```python
faq = {
    "dai": "DAI adalah study club yang mempelajari Artificial Intelligence.",
    "ai": "AI adalah Artificial Intelligence.",
    "python": "Python adalah bahasa pemrograman yang kita gunakan.",
    "belajar": "Kita belajar Python, chatbot, API, dan penerapan AI."
}

pertanyaan = input("Tanyakan sesuatu: ").lower()

if "dai" in pertanyaan:
    print(faq["dai"])
elif "ai" in pertanyaan:
    print(faq["ai"])
elif "python" in pertanyaan:
    print(faq["python"])
elif "belajar" in pertanyaan:
    print(faq["belajar"])
else:
    print("Maaf, saya belum memiliki jawaban.")
```

**Yang berubah:** data FAQ kini terpisah dari logika program.
**Yang masih kurang:** rantai `if-elif` tetap panjang, dan FAQ masih ditulis di dalam kode. Dua masalah ini diselesaikan di bagian berikut.

### 6. Materi Tambahan — Data di File: CSV & JSON

Materi lengkap: [`DAI_Pertemuan_3_Tambahan_Data_CSV_JSON.md`](DAI_Pertemuan_3_Tambahan_Data_CSV_JSON.md). Semua contoh ada di folder [`contoh/`](contoh/).

**CSV** adalah tabel dalam file teks; kolomnya dipisah koma dan baris pertama berisi nama kolom. File ini bisa dibuat dari Google Sheets/Excel.

```text
kata_kunci,kategori,jawaban
dai,organisasi,DAI adalah study club HIMATIF yang mempelajari Artificial Intelligence.
chatbot,materi,"Chatbot adalah program yang bisa diajak bercakap, misalnya untuk menjawab FAQ."
```

**Mini FAQ Bot v2.5** — FAQ dibaca dari CSV, lalu dicari dengan looping:

```python
import csv

faq = {}

with open("faq.csv", encoding="utf-8") as file:
    for baris in csv.DictReader(file):        # setiap baris jadi dictionary
        faq[baris["kata_kunci"]] = baris["jawaban"]

pertanyaan = input("Tanyakan sesuatu: ").lower()
jawaban = "Maaf, saya belum memiliki jawaban."

for kunci in faq:
    if kunci in pertanyaan:
        jawaban = faq[kunci]
        break

print(jawaban)
```

| Mini FAQ Bot v2 | Mini FAQ Bot v2.5 |
|---|---|
| FAQ ditulis di dalam kode | FAQ dibaca dari `faq.csv` |
| Satu `elif` untuk setiap FAQ | Satu `for` untuk semua FAQ |
| Tambah FAQ = ubah kode | Tambah FAQ = tambah baris di CSV |

Konsep penting lain di materi tambahan:

- `with open(...)` membuka file dan menutupnya otomatis.
- `csv.reader` (baris jadi list) vs `csv.DictReader` (baris jadi dictionary).
- Mode file: `"r"` baca, `"w"` tulis ulang (isi lama hilang), `"a"` tambah di akhir.
- `csv.writer` untuk mencatat pertanyaan yang belum terjawab.
- `json.load` untuk membaca JSON yang langsung menjadi dictionary.
- Excel versi Indonesia sering memakai pemisah `;` → gunakan `csv.DictReader(file, delimiter=";")`.

---

## File di Folder Ini

| File | Keterangan |
|------|------------|
| `DAI_Pertemuan_3_List_Dictionary_Looping.md` | Materi lengkap, latihan, tugas, dan rundown 90 menit |
| `DAI_Pertemuan_3_Tambahan_Data_CSV_JSON.md` | Materi tambahan: membaca/menulis CSV, JSON, dan troubleshooting file |
| `DAI-Pertemuan-3-List-Dictionary-dan-Looping.pdf` | Modul bacaan |
| `DAI-Pertemuan-3-Struktur-Data-dan-Perulangan-Python.pdf` | Slide presentasi (versi PDF) |
| `contoh/faq.csv`, `contoh/faq.json` | Data FAQ contoh |
| `contoh/01_baca_csv.py` | Membaca CSV baris per baris (`csv.reader`) |
| `contoh/02_csv_ke_dictionary.py` | Mengisi dictionary FAQ dari CSV (`csv.DictReader`) |
| `contoh/03_mini_faq_bot_csv.py` | Mini FAQ Bot v2.5: data dari CSV + pencarian dengan looping |
| `contoh/04_tulis_csv.py` | Mencatat pertanyaan baru ke `belum_terjawab.csv` |
| `contoh/05_baca_json.py` | Bonus: membaca FAQ dari JSON |

**Menjalankan contoh:** buka terminal di folder `contoh/` (`cd contoh`), lalu `python 03_mini_faq_bot_csv.py`. Jika muncul `FileNotFoundError`, berarti terminal belum berada di folder `contoh/`.

---

## Praktik & Tugas

**Latihan bertingkat — struktur data:**

| Level | Tugas |
|-------|-------|
| 1 — Wajib | List berisi minimal 5 data, tampilkan seluruh isinya dengan `for` |
| 2 — Target | Dictionary berisi minimal 5 FAQ, tampilkan semua key-value dengan looping |
| 3 — Tantangan | Mini FAQ Bot v2: dictionary + `input()` + `.lower()` + `if-elif-else` |
| 4 — Bonus | **FAQ Explorer:** daftar FAQ bernomor dengan `enumerate()` |

**Latihan bertingkat — data CSV:**

| Level | Tugas |
|-------|-------|
| 1 — Wajib | Jalankan contoh 01 dan 02, tambahkan 2 baris FAQ di `faq.csv` |
| 2 — Target | Buat `faq_saya.csv` (min. 5 FAQ) dan Mini FAQ Bot v2.5 yang membacanya |
| 3 — Tantangan | Tampilkan FAQ dikelompokkan per kategori |
| 4 — Bonus | Pertanyaan yang tidak terjawab otomatis dicatat ke `belum_terjawab.csv` |

**Tugas utama — Mini FAQ Bot v2 / v2.5**

- [ ] Minimal 5 FAQ disimpan dalam `dictionary` (v2) atau dibaca dari CSV (v2.5).
- [ ] Memakai `input()` dan `.lower()`.
- [ ] Ada jawaban default jika pertanyaan tidak dikenali.
- [ ] Data FAQ terpisah dari logika program.
- [ ] *Challenge:* menu `1. Lihat daftar FAQ · 2. Tanya sesuatu · 3. Keluar`.

Simpan di `week-03-struktur-data/` pada repository pribadimu beserta `journal.md` (sertakan file CSV-mu).

---

## Checkpoint Pemahaman

1. Apa perbedaan variabel biasa dengan `list`?
2. Mengapa index list dimulai dari `0`?
3. Apa itu key dan value pada dictionary?
4. Mengapa dictionary cocok untuk menyimpan FAQ?
5. Apa yang dihasilkan looping `for` pada dictionary?
6. Mengapa data FAQ sebaiknya disimpan di file, bukan di kode?
7. Apa perbedaan `csv.reader` dan `csv.DictReader`?
8. Apa perbedaan mode file `"w"` dan `"a"`?
9. Mengapa kata kunci pendek seperti `ai` bisa menghasilkan jawaban yang salah?

---

## Referensi

- [The Python Tutorial — Lists](https://docs.python.org/3/tutorial/introduction.html#lists)
- [The Python Tutorial — Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [The Python Tutorial — `for` Statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [The Python Tutorial — Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python Docs — modul `csv`](https://docs.python.org/3/library/csv.html)
- [Python Docs — modul `json`](https://docs.python.org/3/library/json.html)

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| [Modul 02 — Pengenalan AI & Python Dasar](../02-pengenalan-ai-python-dasar/README.md) | Modul 04 — menyusul (lihat [peta kurikulum](../README.md#peta-kurikulum-fase-1)) |
