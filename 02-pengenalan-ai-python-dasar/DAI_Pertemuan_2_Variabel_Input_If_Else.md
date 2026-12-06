# DAI Pertemuan 2
## Dasar Python: Variabel, `input()`, dan `if-else`

> Tema: membuat program yang menerima data dan mengambil keputusan sederhana.

## Tujuan Pembelajaran

Peserta mampu:

- Memahami variabel.
- Menggunakan `input()`.
- Mengenal tipe data dasar.
- Menggunakan `if`, `elif`, dan `else`.
- Menggabungkan konsep tersebut dalam program sederhana.
- Menjelaskan kode, bukan sekadar menyalin.

---

## 1. Variabel

Variabel adalah tempat untuk menyimpan data yang diberi nama.

```python
nama = "Budi"
umur = 19

print(nama)
print(umur)
```

Output:

```text
Budi
19
```

### Aturan penamaan

Benar:

```python
nama = "Budi"
umur_mahasiswa = 20
nilai1 = 90
```

Salah:

```python
1nama = "Budi"        # Tidak boleh diawali angka
nama mahasiswa = ""   # Tidak boleh memakai spasi
```

Gunakan nama yang jelas, misalnya `nama_mahasiswa`, bukan hanya `x`.

> Inti: variabel menyimpan data agar dapat digunakan kembali.

---

## 2. Tipe Data Dasar

| Tipe | Fungsi | Contoh |
|---|---|---|
| `str` | Teks | `"Halo"` |
| `int` | Bilangan bulat | `20` |
| `float` | Bilangan desimal | `3.14` |
| `bool` | Benar/salah | `True` |

```python
nama = "Budi"       # str
umur = 20           # int
tinggi = 170.5      # float
mahasiswa = True    # bool

print(type(umur))
```

---

## 3. `input()`

`input()` digunakan untuk menerima masukan dari pengguna.

```python
nama = input("Siapa nama kamu? ")
print("Halo,", nama)
```

Contoh:

```text
Siapa nama kamu? Zia
Halo, Zia
```

### Input secara default berupa teks

```python
umur = input("Berapa umur kamu? ")
print(type(umur))
```

Walaupun pengguna memasukkan angka, hasilnya bertipe `str`.

Jika ingin mengubahnya menjadi angka:

```python
umur = int(input("Berapa umur kamu? "))
print(type(umur))
```

Gunakan `int()` ketika input digunakan untuk perhitungan atau perbandingan angka.

---

## 4. Latihan 1 — AI Profile

```python
print("=== AI PROFILE ===")

nama = input("Nama kamu: ")
alasan = input("Mengapa ingin belajar AI? ")
ai_favorit = input("AI yang pernah kamu gunakan: ")

print("\\n=== HASIL PROFIL ===")
print("Nama:", nama)
print("Alasan belajar AI:", alasan)
print("AI favorit:", ai_favorit)
```

### Tantangan modifikasi

Tambahkan pertanyaan tentang:

- Jurusan.
- Bahasa pemrograman yang ingin dipelajari.
- Target belajar selama mengikuti DAI.

---

## 5. `if-else`

`if-else` digunakan agar program dapat mengambil keputusan berdasarkan kondisi.

```python
umur = 20

if umur >= 18:
    print("Sudah dewasa")
else:
    print("Belum dewasa")
```

### Struktur dasar

```python
if kondisi:
    # Perintah jika kondisi benar
else:
    # Perintah jika kondisi salah
```

Perhatikan:

- Tanda titik dua `:` setelah kondisi.
- Indentation atau penjorokan kode.

---

## 6. Operator Perbandingan

| Operator | Arti |
|---|---|
| `==` | Sama dengan |
| `!=` | Tidak sama dengan |
| `>` | Lebih besar |
| `<` | Lebih kecil |
| `>=` | Lebih besar atau sama dengan |
| `<=` | Lebih kecil atau sama dengan |

### Perbedaan `=` dan `==`

```python
umur = 20   # Memberikan nilai
umur == 20  # Memeriksa kesamaan
```

Contoh:

```python
nilai = 80

if nilai >= 75:
    print("Lulus")
else:
    print("Belum lulus")
```

---

## 7. `elif`

`elif` digunakan jika terdapat lebih dari dua kemungkinan.

```python
nilai = 85

if nilai >= 90:
    print("Predikat A")
elif nilai >= 80:
    print("Predikat B")
elif nilai >= 70:
    print("Predikat C")
else:
    print("Predikat D")
```

Program akan menjalankan blok kondisi pertama yang bernilai benar.

---

## 8. Latihan 2 — AI Classifier

```python
print("=== AI CLASSIFIER ===")

jenis = input("Masukkan jenis AI (teks/gambar/suara): ")

if jenis == "teks":
    print("Contoh: chatbot atau penerjemah.")
elif jenis == "gambar":
    print("Contoh: pengenalan wajah atau deteksi objek.")
elif jenis == "suara":
    print("Contoh: speech-to-text atau asisten suara.")
else:
    print("Jenis AI belum dikenali.")
```

> Catatan: program ini belum benar-benar belajar seperti AI. Ini adalah program biasa yang menggunakan aturan `if-else`.

---

## 9. Latihan 3 — AI Eligibility Checker

```python
umur = int(input("Masukkan umur kamu: "))

if umur >= 17:
    print("Kamu dapat mengikuti kelas.")
else:
    print("Silakan mengikuti kelas pemula bersama pendamping.")
```

Tantangan:

- Ubah batas umur.
- Ubah pesan output.
- Tambahkan kondisi lain.

---

## 10. Tantangan Akhir — Mini FAQ Bot DAI

```python
print("=== MINI FAQ BOT DAI ===")

pertanyaan = input("Tanyakan sesuatu: ").lower()

if "dai" in pertanyaan:
    print("DAI adalah study club yang mempelajari Artificial Intelligence.")
elif "ai" in pertanyaan:
    print("AI adalah teknologi yang membantu komputer melakukan tugas tertentu.")
elif "belajar" in pertanyaan:
    print("Kita belajar Python, chatbot, API, dan penerapan AI.")
else:
    print("Maaf, saya belum memiliki jawaban.")
```

### Konsep `.lower()`

`.lower()` mengubah teks menjadi huruf kecil.

```python
teks = "HALO"
print(teks.lower())
```

### Konsep `in`

```python
if "dai" in pertanyaan:
```

Artinya program memeriksa apakah teks `dai` terdapat di dalam variabel `pertanyaan`.

---

## 11. Rangkaian Tugas

### Level 1 — Wajib: AI Profile

Minta nama, umur, dan alasan belajar AI, lalu tampilkan kembali datanya.

**Konsep:** variabel dan `input()`.

### Level 2 — Target: AI Classifier

Kenali jenis AI: `teks`, `gambar`, dan `suara`.

**Konsep:** `if`, `elif`, dan `else`.

### Level 3 — Tantangan: AI Eligibility Checker

Periksa syarat mengikuti kelas berdasarkan umur.

**Konsep:** `int()`, operator perbandingan, dan `if-else`.

### Level 4 — Tantangan Tambahan: Mini FAQ Bot

Buat minimal tiga kata kunci: `dai`, `python`, dan `ai`.

---

## 12. Pertanyaan Diskusi

1. Apa fungsi variabel?
2. Apa yang terjadi ketika menggunakan `input()`?
3. Mengapa input angka perlu diubah dengan `int()`?
4. Apa perbedaan `=` dan `==`?
5. Apa fungsi `else`?
6. Apa yang terjadi jika semua kondisi salah?
7. Apa fungsi `.lower()`?
8. Apakah Mini FAQ Bot sudah termasuk AI yang benar-benar belajar? Jelaskan.

---

## 13. Checkpoint

- [ ] Membuat minimal tiga variabel.
- [ ] Menggunakan `input()`.
- [ ] Menggunakan `int()` untuk input angka.
- [ ] Membuat `if-else`.
- [ ] Menggunakan `elif`.
- [ ] Menjelaskan setiap bagian kode.
- [ ] Memodifikasi program tanpa hanya menyalin.

---

## 14. Pembagian Level Peserta

- **Level 1:** wajib diselesaikan semua peserta.
- **Level 2:** target utama pertemuan.
- **Level 3:** tantangan bagi peserta yang lebih cepat.
- **Level 4:** tantangan tambahan jika waktu memungkinkan.

Yang paling penting bukan menyelesaikan semua level, tetapi memahami alur kode dan mampu menjelaskannya.

---

## 15. Format Pertemuan 90 Menit

| Durasi | Kegiatan |
|---|---|
| 10 menit | Pembukaan dan review |
| 20 menit | Variabel dan `input()` |
| 15 menit | `if`, `elif`, dan `else` |
| 10 menit | Demonstrasi kode |
| 25 menit | Praktik dan tugas |
| 5 menit | Diskusi kesalahan umum |
| 5 menit | Kesimpulan dan checkpoint |

---

## Kesimpulan

Tiga konsep utama pertemuan ini:

1. **Variabel** untuk menyimpan data.
2. **`input()`** untuk menerima data dari pengguna.
3. **`if-else`** untuk membuat keputusan berdasarkan kondisi.

Ketiganya menjadi fondasi untuk membuat program interaktif dan chatbot sederhana pada tahap berikutnya.
