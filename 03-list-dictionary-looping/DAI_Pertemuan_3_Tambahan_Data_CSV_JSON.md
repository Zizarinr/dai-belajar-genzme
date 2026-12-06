# DAI Pertemuan 3 — Materi Tambahan
## Menyimpan Data di File: CSV dan JSON

> **Tema:** memindahkan data FAQ dari dalam kode ke file, sehingga FAQ bisa ditambah tanpa mengubah program.

Materi ini melanjutkan bagian *List, Dictionary, dan Looping*. Semua contoh kode ada di folder [`contoh/`](contoh/).

---

## 🎯 Tujuan Pembelajaran

Setelah mempelajari materi ini, peserta mampu:

- Menjelaskan mengapa data sebaiknya dipisah dari kode.
- Mengenali format CSV dan membukanya di spreadsheet.
- Membaca file CSV dengan modul `csv`.
- Mengubah isi CSV menjadi dictionary FAQ.
- Mencari jawaban FAQ dengan looping, tanpa `if-elif` panjang.
- Menulis data baru ke file CSV.
- Mengenal JSON sebagai alternatif CSV.

---

# 1. Masalah: FAQ Masih Ada di Dalam Kode

Di Mini FAQ Bot v2, data FAQ sudah ada di dictionary:

```python
faq = {
    "dai": "DAI adalah study club ...",
    "python": "Python adalah ...",
}
```

Tetapi dictionary itu masih **ditulis di dalam kode**. Akibatnya:

- Pengurus yang tidak bisa Python sulit menambah FAQ.
- Setiap ada FAQ baru, file program harus diubah.
- Data dari survei mahasiswa (biasanya di Google Sheets/Excel) harus diketik ulang.

Solusinya: simpan FAQ di **file data**, lalu biarkan program **membacanya**.

```text
faq.csv  ──(dibaca)──►  dictionary faq  ──(dicari)──►  jawaban bot
 data                     di memori                       output
```

---

# 2. Apa Itu CSV?

CSV (*Comma-Separated Values*) adalah file teks berisi tabel. Setiap baris adalah satu data, dan kolomnya dipisah koma.

Isi `contoh/faq.csv`:

```text
kata_kunci,kategori,jawaban
dai,organisasi,DAI adalah study club HIMATIF yang mempelajari Artificial Intelligence.
python,materi,Python adalah bahasa pemrograman yang kita gunakan di DAI.
chatbot,materi,"Chatbot adalah program yang bisa diajak bercakap, misalnya untuk menjawab FAQ."
```

Jika dibuka di Excel/Google Sheets, tampilannya menjadi tabel:

| kata_kunci | kategori | jawaban |
|---|---|---|
| dai | organisasi | DAI adalah study club HIMATIF ... |
| python | materi | Python adalah bahasa pemrograman ... |
| chatbot | materi | Chatbot adalah program yang bisa diajak bercakap, misalnya ... |

### Aturan penting

- **Baris pertama** adalah nama kolom (*header*).
- Jika isi kolom mengandung **koma**, bungkus dengan tanda kutip `"..."` (lihat baris `chatbot`). Spreadsheet melakukannya otomatis saat menyimpan.
- Simpan dengan encoding **UTF-8**.

---

# 3. Membuka File di Python: `with open()`

```python
with open("faq.csv", encoding="utf-8") as file:
    isi = file.read()
    print(isi)
```

Cara membacanya:

> "Buka file `faq.csv` sebagai `file`. Selama berada di dalam blok ini, file bisa dipakai. Setelah blok selesai, Python menutup file secara otomatis."

| Bagian | Arti |
|---|---|
| `open("faq.csv")` | Membuka file bernama `faq.csv` |
| `encoding="utf-8"` | Agar huruf dan simbol terbaca benar |
| `as file` | Nama variabel untuk file yang dibuka |
| `with` | File otomatis ditutup setelah blok selesai |

---

# 4. Membaca CSV dengan `csv.reader`

Python punya modul bawaan `csv` (tidak perlu instal apa pun).

```python
import csv

with open("faq.csv", encoding="utf-8") as file:
    pembaca = csv.reader(file)

    for baris in pembaca:
        print(baris)
```

Output:

```text
['kata_kunci', 'kategori', 'jawaban']
['dai', 'organisasi', 'DAI adalah study club HIMATIF yang mempelajari Artificial Intelligence.']
['python', 'materi', 'Python adalah bahasa pemrograman yang kita gunakan di DAI.']
...
```

Setiap baris menjadi **list**. Jadi `baris[0]` adalah kata kunci dan `baris[2]` adalah jawaban — konsep index yang sudah kita pelajari.

📄 Contoh: [`contoh/01_baca_csv.py`](contoh/01_baca_csv.py)

---

# 5. Lebih Mudah: `csv.DictReader`

`DictReader` memakai baris pertama sebagai nama kolom, sehingga setiap baris menjadi **dictionary**.

```python
import csv

faq = {}  # dictionary kosong

with open("faq.csv", encoding="utf-8") as file:
    pembaca = csv.DictReader(file)

    for baris in pembaca:
        kunci = baris["kata_kunci"]
        faq[kunci] = baris["jawaban"]

print("Jumlah FAQ:", len(faq))
```

Isi `baris` pada setiap putaran:

```python
{"kata_kunci": "dai", "kategori": "organisasi", "jawaban": "DAI adalah ..."}
```

Kita mengambil dua kolom saja untuk mengisi dictionary `faq`:

```text
faq["dai"]    = "DAI adalah study club ..."
faq["python"] = "Python adalah bahasa ..."
```

> Mengakses kolom dengan nama (`baris["jawaban"]`) lebih mudah dibaca daripada index (`baris[2]`), dan tidak rusak jika urutan kolom berubah.

📄 Contoh: [`contoh/02_csv_ke_dictionary.py`](contoh/02_csv_ke_dictionary.py)

---

# 6. Mini FAQ Bot v2.5 — Data dari CSV + Looping

Ingat masalah di Mini FAQ Bot v2: rantai `if-elif` tetap panjang. Dengan looping, masalah itu selesai.

```python
import csv

faq = {}

with open("faq.csv", encoding="utf-8") as file:
    for baris in csv.DictReader(file):
        faq[baris["kata_kunci"]] = baris["jawaban"]

pertanyaan = input("Tanyakan sesuatu: ").lower()

jawaban = "Maaf, saya belum memiliki jawaban."

for kunci in faq:
    if kunci in pertanyaan:
        jawaban = faq[kunci]
        break

print(jawaban)
```

### Apa yang berubah?

| Mini FAQ Bot v2 | Mini FAQ Bot v2.5 |
|---|---|
| FAQ ditulis di dalam kode | FAQ dibaca dari `faq.csv` |
| Satu `elif` untuk setiap FAQ | Satu `for` untuk semua FAQ |
| Tambah FAQ = ubah kode | Tambah FAQ = tambah baris di CSV |

### Penjelasan bagian baru

- `jawaban = "Maaf, ..."` — jawaban **default** disiapkan dulu. Jika tidak ada yang cocok, inilah yang dicetak.
- `for kunci in faq:` — periksa setiap kata kunci.
- `if kunci in pertanyaan:` — apakah kata kunci ada di kalimat pengguna?
- `break` — berhenti mencari begitu menemukan yang cocok.

📄 Contoh: [`contoh/03_mini_faq_bot_csv.py`](contoh/03_mini_faq_bot_csv.py)

### Keterbatasan yang perlu diketahui

`in` memeriksa **potongan teks**, bukan kata utuh. Kata kunci pendek seperti `ai` juga cocok dengan "p**ai**", "s**ai**ntek", atau "s**ai**ya". Untuk sementara:

- Pilih kata kunci yang cukup spesifik.
- Urutkan baris CSV dari kata kunci yang paling spesifik.

Cara pencocokan yang lebih baik akan dibahas di materi Chatbot & NLP.

---

# 7. Menulis ke CSV

Program juga bisa **menyimpan** data. Contoh berguna: mencatat pertanyaan yang belum bisa dijawab bot, sebagai bahan FAQ baru.

```python
import csv

pertanyaan = input("Pertanyaan yang belum terjawab: ")
nama = input("Nama penanya: ")

with open("belum_terjawab.csv", "a", encoding="utf-8", newline="") as file:
    penulis = csv.writer(file)
    penulis.writerow([pertanyaan, nama])
```

| Mode | Arti |
|---|---|
| `"r"` (default) | *read* — hanya membaca |
| `"w"` | *write* — menulis dari awal, **isi lama terhapus** |
| `"a"` | *append* — menambah di akhir, isi lama tetap |

`newline=""` mencegah munculnya baris kosong tambahan di Windows.

📄 Contoh: [`contoh/04_tulis_csv.py`](contoh/04_tulis_csv.py)

---

# 8. Bonus: JSON

JSON (*JavaScript Object Notation*) adalah format data yang bentuknya mirip dictionary Python. Banyak API (yang akan kita pelajari di Modul 04) mengirim data dalam format JSON.

`contoh/faq.json`:

```json
{
  "dai": "DAI adalah study club HIMATIF yang mempelajari Artificial Intelligence.",
  "python": "Python adalah bahasa pemrograman yang kita gunakan di DAI."
}
```

```python
import json

with open("faq.json", encoding="utf-8") as file:
    faq = json.load(file)   # langsung menjadi dictionary

print(faq["dai"])
```

📄 Contoh: [`contoh/05_baca_json.py`](contoh/05_baca_json.py)

### CSV atau JSON?

| | CSV | JSON |
|---|---|---|
| Bentuk | Tabel | Bertingkat (seperti dictionary) |
| Diedit lewat | Excel, Google Sheets | Code editor |
| Cocok untuk | Daftar FAQ yang diisi banyak orang | Data dari API, struktur bertingkat |
| Di DAI dipakai untuk | Dataset FAQ (Pertemuan "Kumpulkan FAQ") | Respons API (Modul 04) |

---

# 9. Dari Google Sheets/Excel ke CSV

Data FAQ hasil survei biasanya ada di spreadsheet.

**Google Sheets:** File → Download → *Comma-separated values (.csv)*.

**Excel:** File → Save As → pilih **CSV UTF-8 (Comma delimited)**.

⚠️ **Jebakan Excel di laptop berbahasa Indonesia:** Excel sering menyimpan CSV dengan pemisah **titik koma** (`;`), bukan koma. Gejalanya: semua isi baris masuk ke satu kolom, atau muncul `KeyError`. Solusinya:

```python
pembaca = csv.DictReader(file, delimiter=";")
```

Jika nama kolom pertama terbaca aneh seperti `'﻿kata_kunci'`, ganti encoding menjadi `encoding="utf-8-sig"`.

---

# 10. Error yang Sering Muncul

| Error | Penyebab umum | Solusi |
|---|---|---|
| `FileNotFoundError: faq.csv` | Program dijalankan dari folder lain | Buka terminal di folder `contoh/` (`cd contoh`) lalu jalankan lagi, atau buka folder `contoh` di VS Code |
| `KeyError: 'jawaban'` | Nama kolom di header berbeda, ada spasi, atau pemisahnya `;` | Cek baris pertama CSV; pakai `delimiter=";"` bila perlu |
| `UnicodeDecodeError` | File tidak disimpan sebagai UTF-8 | Simpan ulang sebagai *CSV UTF-8* atau pakai `encoding="utf-8-sig"` |
| Kolom jawaban terpotong | Jawaban mengandung koma tanpa tanda kutip | Bungkus dengan `"..."` atau edit lewat spreadsheet |
| Data lama hilang | Menulis dengan mode `"w"` | Pakai mode `"a"` untuk menambah |

---

# 11. Latihan

### Level 1 — Wajib
Jalankan `01_baca_csv.py` dan `02_csv_ke_dictionary.py`. Tambahkan **2 baris FAQ baru** di `faq.csv`, lalu pastikan jumlah FAQ bertambah.

### Level 2 — Target
Buat `faq_saya.csv` berisi **minimal 5 FAQ** buatanmu sendiri (kolom: `kata_kunci`, `kategori`, `jawaban`), lalu buat Mini FAQ Bot v2.5 yang membacanya.

### Level 3 — Tantangan
Tampilkan FAQ **per kategori**. Contoh output:

```text
[organisasi]
- dai
[materi]
- python
- chatbot
```

Petunjuk: saat looping `DictReader`, cetak `baris["kategori"]` dan `baris["kata_kunci"]`; untuk mengelompokkan, simpan ke dictionary yang value-nya berupa list.

### Level 4 — Bonus
Gabungkan bot dengan `04_tulis_csv.py`: jika bot tidak menemukan jawaban, pertanyaan pengguna **otomatis** dicatat ke `belum_terjawab.csv`.

---

# 12. Pertanyaan Diskusi

1. Mengapa data FAQ sebaiknya dipisah dari kode program?
2. Apa perbedaan `csv.reader` dan `csv.DictReader`?
3. Apa fungsi `with` saat membuka file?
4. Apa perbedaan mode `"w"` dan `"a"`?
5. Mengapa Mini FAQ Bot v2.5 tidak lagi membutuhkan `if-elif` panjang?
6. Mengapa kata kunci `ai` bisa menimbulkan jawaban yang salah?
7. Kapan lebih cocok memakai CSV, dan kapan JSON?

---

# 13. Checkpoint

- [ ] Menjelaskan apa itu CSV dan aturan header-nya.
- [ ] Membuka file dengan `with open(..., encoding="utf-8")`.
- [ ] Membaca CSV dengan `csv.reader` dan `csv.DictReader`.
- [ ] Mengisi dictionary dari CSV menggunakan looping.
- [ ] Mencari jawaban FAQ dengan `for` + `in` + `break`.
- [ ] Menulis baris baru ke CSV dengan mode `"a"`.
- [ ] Mengatasi minimal satu error file sendiri.

---

## Kesimpulan

> **Perjalanan Mini FAQ Bot:**
>
> `v1: if-elif` → `v2: dictionary` → **`v2.5: dictionary dari CSV + looping`** → `v3: fungsi` → `Bot Telegram`

Dengan memisahkan data ke file CSV, siapa pun di HIMATIF bisa menambah FAQ lewat spreadsheet, sementara program cukup membacanya. Ini cara yang sama yang akan dipakai bot Telegram kita nanti.
