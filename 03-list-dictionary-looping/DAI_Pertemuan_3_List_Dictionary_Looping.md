# DAI Pertemuan 3
## Struktur Data & Perulangan Python: List, Dictionary, dan Looping

> **Tema:** Dari menyimpan satu data menjadi mengelola banyak data — fondasi menuju FAQ Bot.

---

## 🎯 Tujuan Pembelajaran

Setelah mengikuti pertemuan ini, peserta mampu:

- Memahami mengapa program membutuhkan struktur data.
- Menggunakan `list` untuk menyimpan banyak data.
- Mengakses dan mengubah isi `list`.
- Memahami `dictionary` sebagai pasangan key-value.
- Mengakses data dari `dictionary`.
- Memahami konsep perulangan dengan `for`.
- Menggabungkan `dictionary` dan `looping` dalam program sederhana.
- Mengembangkan Mini FAQ Bot dari pertemuan sebelumnya.

---

# 1. Review Pertemuan Sebelumnya

Pada Pertemuan 2 kita sudah belajar:

- Variabel
- `input()`
- `if`
- `elif`
- `else`
- Operator perbandingan

Contoh Mini FAQ Bot:

```python
pertanyaan = input("Tanyakan sesuatu: ").lower()

if "dai" in pertanyaan:
    print("DAI adalah study club Artificial Intelligence.")
elif "ai" in pertanyaan:
    print("AI adalah Artificial Intelligence.")
elif "belajar" in pertanyaan:
    print("Kita belajar Python, chatbot, API, dan AI.")
else:
    print("Maaf, saya belum memiliki jawaban.")
```

## Masalahnya...

Bayangkan FAQ kita sudah memiliki **20, 50, atau 100 pertanyaan**.

Apakah kita akan terus menulis seperti ini?

```python
if "dai" in pertanyaan:
    ...
elif "ai" in pertanyaan:
    ...
elif "python" in pertanyaan:
    ...
elif "pendaftaran" in pertanyaan:
    ...
```

Tentu akan semakin panjang dan sulit dikelola.

Kita membutuhkan cara untuk **menyimpan banyak data dengan lebih rapi**.

Di sinilah `list`, `dictionary`, dan `looping` mulai berguna.

---

# 2. List

## Apa Itu List?

`list` adalah struktur data yang digunakan untuk menyimpan **banyak nilai dalam satu variabel**.

Contoh:

```python
buah = ["apel", "mangga", "jeruk"]
```

Daripada membuat:

```python
buah1 = "apel"
buah2 = "mangga"
buah3 = "jeruk"
```

kita bisa menggunakan satu list:

```python
buah = ["apel", "mangga", "jeruk"]
```

## Mengakses Isi List

Setiap data memiliki posisi yang disebut **index**.

Index dimulai dari `0`.

```text
Index:   0        1         2
         ↓        ↓         ↓
        apel    mangga    jeruk
```

Dalam Python:

```python
buah = ["apel", "mangga", "jeruk"]

print(buah[0])
print(buah[1])
print(buah[2])
```

Output:

```text
apel
mangga
jeruk
```

> **Ingat:** Index Python dimulai dari `0`, bukan `1`.

---

# 3. Mengubah Isi List

List dapat diubah setelah dibuat.

```python
buah = ["apel", "mangga", "jeruk"]

buah[1] = "pisang"

print(buah)
```

Output:

```text
['apel', 'pisang', 'jeruk']
```

## Menambahkan Data

Gunakan `.append()`.

```python
buah = ["apel", "mangga"]

buah.append("jeruk")

print(buah)
```

Output:

```text
['apel', 'mangga', 'jeruk']
```

## Menghapus Data

Gunakan `.remove()`.

```python
buah = ["apel", "mangga", "jeruk"]

buah.remove("mangga")

print(buah)
```

Output:

```text
['apel', 'jeruk']
```

---

# 4. Latihan 1 — Daftar AI Favorit

Buat list berisi beberapa teknologi atau aplikasi AI yang pernah digunakan.

```python
ai_favorit = ["ChatGPT", "Gemini", "Copilot"]

print(ai_favorit)
```

Kemudian coba:

1. Tampilkan item pertama.
2. Tambahkan satu AI menggunakan `.append()`.
3. Ubah salah satu data.
4. Hapus salah satu data.

Contoh:

```python
ai_favorit.append("NotebookLM")
print(ai_favorit)
```

---

# 5. Dictionary

## Apa Itu Dictionary?

`dictionary` digunakan untuk menyimpan data dalam bentuk **key-value**.

Bayangkan seperti kamus:

```text
kata → arti
```

Dalam Python:

```python
mahasiswa = {
    "nama": "Budi",
    "umur": 20,
    "jurusan": "Teknik Informatika"
}
```

Di sini:

- `nama` adalah **key**.
- `Budi` adalah **value**.
- `umur` adalah **key**.
- `20` adalah **value**.

---

# 6. Mengakses Dictionary

Gunakan key untuk mengambil value.

```python
mahasiswa = {
    "nama": "Budi",
    "umur": 20,
    "jurusan": "Teknik Informatika"
}

print(mahasiswa["nama"])
print(mahasiswa["jurusan"])
```

Output:

```text
Budi
Teknik Informatika
```

## Mengubah Data

```python
mahasiswa["umur"] = 21
```

## Menambahkan Data

```python
mahasiswa["angkatan"] = 2025
```

Sekarang dictionary memiliki data baru.

---

# 7. Kenapa Dictionary Cocok untuk FAQ?

Perhatikan contoh berikut:

```python
faq = {
    "dai": "Study club yang mempelajari Artificial Intelligence.",
    "python": "Bahasa pemrograman yang kita gunakan.",
    "ai": "Artificial Intelligence."
}
```

Sekarang pertanyaan dan jawabannya dapat disimpan dalam satu struktur data.

Kita dapat mengambil jawaban berdasarkan key:

```python
print(faq["dai"])
```

Output:

```text
Study club yang mempelajari Artificial Intelligence.
```

Ini jauh lebih rapi dibandingkan membuat banyak variabel terpisah.

---

# 8. Looping

## Apa Itu Looping?

Looping adalah proses menjalankan perintah **berulang kali**.

Contoh sederhana:

```python
for i in range(5):
    print("Halo")
```

Output:

```text
Halo
Halo
Halo
Halo
Halo
```

Daripada menulis:

```python
print("Halo")
print("Halo")
print("Halo")
print("Halo")
print("Halo")
```

kita dapat menggunakan perulangan.

---

# 9. `for` pada List

Looping sangat berguna ketika kita ingin memproses setiap data dalam list.

```python
buah = ["apel", "mangga", "jeruk"]

for item in buah:
    print(item)
```

Output:

```text
apel
mangga
jeruk
```

## Cara Membacanya

```python
for item in buah:
    print(item)
```

Bacalah sebagai:

> "Untuk setiap `item` yang ada di `buah`, tampilkan `item`."

Nama `item` bebas diganti:

```python
for buah_saat_ini in buah:
    print(buah_saat_ini)
```

---

# 10. Looping pada Dictionary

Kita juga dapat melakukan looping terhadap dictionary.

```python
faq = {
    "dai": "Study club AI",
    "python": "Bahasa pemrograman",
    "ai": "Artificial Intelligence"
}

for key in faq:
    print(key)
```

Output:

```text
dai
python
ai
```

Jika ingin mengambil jawabannya:

```python
for key in faq:
    print(key, "→", faq[key])
```

Output:

```text
dai → Study club AI
python → Bahasa pemrograman
ai → Artificial Intelligence
```

---

# 11. Latihan 2 — Menampilkan FAQ

Buat dictionary FAQ sederhana.

```python
faq = {
    "dai": "Study club Artificial Intelligence.",
    "python": "Bahasa pemrograman yang digunakan dalam pembelajaran.",
    "ai": "Artificial Intelligence.",
    "chatbot": "Program yang dapat berinteraksi dengan pengguna melalui percakapan."
}
```

Kemudian tampilkan semua FAQ menggunakan looping.

```python
for pertanyaan in faq:
    print(pertanyaan, "→", faq[pertanyaan])
```

---

# 12. Menggabungkan Konsep

Sekarang kita memiliki tiga konsep penting:

```text
LIST
 ↓
Menyimpan banyak data

DICTIONARY
 ↓
Menyimpan data key-value

LOOPING
 ↓
Memproses data berulang kali
```

Ketiganya akan sering digunakan ketika membuat aplikasi nyata.

---

# 13. Mini FAQ Bot v2

Sekarang kita upgrade bot dari Pertemuan 2.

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

## Apa yang Berubah?

Pada versi sebelumnya, jawaban ditulis langsung di dalam setiap kondisi.

Sekarang jawaban disimpan dalam dictionary:

```python
faq = {
    "dai": "...",
    "ai": "...",
    "python": "..."
}
```

Ini membuat **data FAQ terpisah dari logika program**.

Namun masih ada masalah:

```python
if "dai" in pertanyaan:
    ...
elif "ai" in pertanyaan:
    ...
elif "python" in pertanyaan:
    ...
```

Kalau FAQ bertambah menjadi 100 data, bagian ini masih akan panjang.

> **Jangan khawatir.** Kita belum perlu menyelesaikan masalah itu sekarang. Ini akan menjadi jembatan menuju materi berikutnya.

---

# 14. Tantangan — FAQ Explorer

Buat program yang menampilkan semua pertanyaan yang tersedia.

Contoh output:

```text
=== FAQ DAI ===

1. dai
2. ai
3. python
4. belajar
```

Gunakan dictionary dan looping.

Petunjuk:

```python
for key in faq:
    print(key)
```

## Tantangan Tambahan

Tampilkan nomor secara otomatis menggunakan:

```python
for nomor, key in enumerate(faq):
    print(nomor + 1, key)
```

> Jika `enumerate()` belum dipahami, tidak masalah. Anggap sebagai bonus dan fokus dulu pada `for` dasar.

---

# 15. Tugas Utama Pertemuan 3

## Mini FAQ Bot v2

Kembangkan Mini FAQ Bot dengan ketentuan:

### Wajib

- [ ] Memiliki minimal 5 FAQ.
- [ ] FAQ disimpan dalam `dictionary`.
- [ ] Menggunakan `input()`.
- [ ] Menggunakan `.lower()`.
- [ ] Menggunakan `if-elif-else`.
- [ ] Program memberikan jawaban berdasarkan input pengguna.

### Target

Pisahkan data FAQ dari logika program agar mudah ditambah atau diubah.

### Challenge

Tambahkan menu:

```text
=== DAI FAQ BOT ===
1. Lihat daftar FAQ
2. Tanya sesuatu
3. Keluar
```

Peserta boleh menggunakan `if-elif-else` terlebih dahulu. Looping menu akan menjadi materi lanjutan.

---

# 16. Pertanyaan Diskusi

Gunakan pertanyaan berikut untuk mengecek pemahaman:

1. Apa perbedaan variabel biasa dengan `list`?
2. Mengapa index list dimulai dari `0`?
3. Apa fungsi `.append()`?
4. Apa itu key dan value pada dictionary?
5. Mengapa dictionary cocok digunakan untuk menyimpan FAQ?
6. Apa fungsi `for`?
7. Apa yang terjadi jika kita melakukan looping pada sebuah list?
8. Apa yang terjadi jika kita melakukan looping pada dictionary?
9. Mengapa menyimpan FAQ di dictionary lebih rapi daripada menulis semua jawaban langsung di `if-elif`?
10. Menurut kalian, apa yang masih kurang dari Mini FAQ Bot v2 agar benar-benar praktis digunakan?

---

# 17. Checkpoint

Peserta dianggap memahami materi jika mampu:

- [ ] Membuat list.
- [ ] Mengakses item list menggunakan index.
- [ ] Menambahkan item menggunakan `.append()`.
- [ ] Membuat dictionary.
- [ ] Mengakses value menggunakan key.
- [ ] Melakukan looping dengan `for`.
- [ ] Melakukan looping pada list.
- [ ] Melakukan looping pada dictionary.
- [ ] Menjelaskan hubungan dictionary dengan FAQ.
- [ ] Mengembangkan Mini FAQ Bot dari versi sebelumnya.

---

# 18. Pembagian Level Tugas

## Level 1 — Wajib

Buat list berisi minimal 5 data dan tampilkan seluruh isinya menggunakan `for`.

## Level 2 — Target

Buat dictionary berisi minimal 5 FAQ dan tampilkan seluruh key-value menggunakan looping.

## Level 3 — Tantangan

Buat Mini FAQ Bot v2 menggunakan dictionary + `input()` + `if-elif-else`.

## Level 4 — Bonus

Buat daftar FAQ bernomor menggunakan `enumerate()`.

---

# 19. Format Pertemuan 90 Menit

| Durasi | Kegiatan |
|---|---|
| 10 menit | Review Pertemuan 2 + bedah Mini FAQ Bot |
| 15 menit | Konsep List |
| 15 menit | Konsep Dictionary |
| 15 menit | Konsep Looping `for` |
| 10 menit | Demo Mini FAQ Bot v2 |
| 20 menit | Praktik tugas |
| 5 menit | Review kesalahan dan diskusi |

---

# 20. Kesimpulan

Pada pertemuan ini kita naik satu tingkat dari program yang hanya menyimpan satu data menjadi program yang mampu mengelola banyak data.

**List** digunakan untuk menyimpan banyak data.

**Dictionary** digunakan untuk menyimpan data dalam bentuk key-value.

**Looping** digunakan untuk memproses data secara berulang.

Ketiga konsep tersebut akan menjadi fondasi penting sebelum kita masuk ke **function, API, dan chatbot yang lebih nyata**.

> **Perjalanan kita:**
>
> `Variabel → Input → If-Else → List → Dictionary → Looping → Function → API → Chatbot`
