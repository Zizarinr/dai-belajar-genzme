# Modul 02 — Pengenalan AI & Python Dasar

**Fase 1 · Fondasi · Pertemuan 2**

> Kita tidak hanya ingin menjadi pengguna AI. Kita ingin memahami AI dan, secara bertahap, membangun solusi yang memanfaatkannya.

Modul ini punya dua bagian:

- **Bagian A — AI dari Nol:** peta besar AI, cara kerja umum, manfaat, dan keterbatasannya.
- **Bagian B — Python Dasar:** variabel, `input()`, dan `if-elif-else` sampai menjadi Mini FAQ Bot pertama.

---

## Tujuan Pembelajaran

Setelah menyelesaikan modul ini, peserta diharapkan mampu:

1. Menjelaskan AI dengan bahasa sendiri dan menyebutkan contohnya.
2. Membedakan program berbasis aturan dan sistem AI.
3. Menjelaskan hubungan data, training, model, input, dan output.
4. Menjelaskan istilah AI, Machine Learning, Deep Learning, NLP, Computer Vision, dan Generative AI secara sederhana.
5. Memahami mengapa hasil AI harus diverifikasi.
6. Membuat variabel dan mengenal tipe data dasar.
7. Menerima masukan pengguna dengan `input()`.
8. Membuat keputusan dengan `if`, `elif`, dan `else`.

---

## Bagian A — AI dari Nol

### 1. Apa Itu AI?

Artificial Intelligence adalah bidang ilmu komputer yang membuat sistem mampu melakukan tugas yang biasanya butuh kemampuan manusia: mengenali pola, memahami bahasa, membuat prediksi, atau menghasilkan teks/gambar/suara/kode. AI **tidak** berarti komputer punya kesadaran.

### 2. Program Biasa vs Sistem AI

| Program biasa | Sistem AI |
|---------------|-----------|
| Aturan ditulis langsung oleh programmer | Model mempelajari pola dari data |
| Cocok untuk aturan yang jelas | Cocok untuk pola yang sulit ditulis manual |
| Output pasti sesuai logika | Output bisa probabilistik, tidak selalu pasti |

Kalkulator dan program `if-else` sederhana **bukan** AI.

### 3. Peta Istilah

```text
Artificial Intelligence
└── Machine Learning        ← belajar pola dari data
    └── Deep Learning       ← jaringan saraf berlapis
        └── Banyak sistem Generative AI modern
```

- **NLP** — pemrosesan bahasa manusia (chatbot, penerjemah).
- **Computer Vision** — pemrosesan gambar (deteksi wajah, OCR).
- **Generative AI** — menghasilkan konten baru.

### 4. Bagaimana AI Belajar?

```text
Data → Training → Model → Input baru → Prediksi / Output
```

### 5. Cara Kerja Chatbot dan Arah DAI

```text
Pertanyaan pengguna
        ↓
Cek FAQ / aturan
        ↓
Ditemukan?  ── ya ──► Jawaban terverifikasi
        │
       tidak
        ↓
Fallback atau proses AI
```

DAI membangun sistem FAQ sederhana dulu, baru menambahkan AI.

### 6. Istilah Generative AI

| Istilah | Arti singkat |
|---------|--------------|
| Prompt | Instruksi/input untuk model AI |
| Context | Informasi yang tersedia bagi sistem |
| Hallucination | Jawaban meyakinkan tetapi salah atau dibuat-buat |
| API | Cara aplikasi berkomunikasi dengan layanan lain |

### 7. Keterbatasan dan Risiko

Output tidak selalu benar · bias · privasi (jangan masukkan password atau data pribadi) · ketergantungan · keamanan (prompt injection, kebocoran data).

> Gunakan AI untuk membantu berpikir, bukan untuk menghentikan proses berpikir.

---

## Bagian B — Python Dasar: Variabel, `input()`, `if-else`

### 1. Variabel dan Tipe Data

```python
nama = "Budi"       # str
umur = 20           # int
tinggi = 170.5      # float
mahasiswa = True    # bool

print(type(umur))
```

Nama variabel tidak boleh diawali angka dan tidak boleh berisi spasi. Gunakan nama yang jelas seperti `nama_mahasiswa`.

### 2. `input()`

```python
nama = input("Siapa nama kamu? ")
print("Halo,", nama)

umur = int(input("Berapa umur kamu? "))  # input selalu str, ubah dengan int()
```

### 3. `if`, `elif`, `else`

```python
nilai = 85

if nilai >= 90:
    print("Predikat A")
elif nilai >= 80:
    print("Predikat B")
else:
    print("Predikat C")
```

Perhatikan titik dua `:` dan **indentasi**. Program menjalankan blok kondisi **pertama** yang bernilai benar.

| Operator | Arti |
|----------|------|
| `==` / `!=` | sama dengan / tidak sama dengan |
| `>` / `<` | lebih besar / lebih kecil |
| `>=` / `<=` | lebih besar-sama / lebih kecil-sama |

`=` memberi nilai, `==` membandingkan nilai.

### 4. Mini FAQ Bot v1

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

- `.lower()` mengubah teks menjadi huruf kecil agar "DAI" dan "dai" dianggap sama.
- `in` memeriksa apakah sebuah kata ada di dalam teks.

Bot ini **belum AI** — ia hanya program berbasis aturan. Itulah fondasinya.

---

## File di Folder Ini

| File | Keterangan |
|------|------------|
| `DAI_Pertemuan_2_AI_dari_Nol.md` | Materi Bagian A, aktivitas kelas, quiz, dan catatan pemateri |
| `DAI_Pertemuan_2_Variabel_Input_If_Else.md` | Materi Bagian B, latihan bertingkat, dan rundown |
| `Dasar-Python-Variabel-Input-and-Keputusan.pptx` | Slide presentasi Bagian B |
| `pertemuan 2 - dasar python.pdf` | Modul bacaan Bagian B |

---

## Praktik & Tugas

**Tugas GitHub (Bagian A):** buat `week-02-ai-literacy/ai-observation.md` berisi tiga contoh teknologi AI di sekitarmu (nama, masalah yang dibantu, input, output, manfaat, keterbatasan) dan refleksi singkat.

**Latihan bertingkat (Bagian B):**

| Level | Program | Konsep |
|-------|---------|--------|
| 1 — Wajib | **AI Profile:** minta nama, umur, alasan belajar AI, lalu tampilkan kembali | variabel, `input()` |
| 2 — Target | **AI Classifier:** kenali jenis AI `teks` / `gambar` / `suara` | `if-elif-else` |
| 3 — Tantangan | **AI Eligibility Checker:** cek syarat ikut kelas berdasarkan umur | `int()`, perbandingan |
| 4 — Bonus | **Mini FAQ Bot:** minimal tiga kata kunci (`dai`, `python`, `ai`) | `.lower()`, `in` |

Simpan hasilnya di `week-02-python-dasar/` pada repository pribadimu.

> Catatan untuk AI Profile: gunakan `print("\n=== HASIL PROFIL ===")` (satu garis miring) agar baris baru tercetak dengan benar.

---

## Checkpoint Pemahaman

1. Apa yang dimaksud dengan AI? Apakah semua program otomatis adalah AI?
2. Apa hubungan Machine Learning dan Deep Learning?
3. Apa hubungan NLP dengan chatbot?
4. Mengapa hasil AI perlu diverifikasi?
5. Apa fungsi variabel?
6. Mengapa input angka perlu diubah dengan `int()`?
7. Apa perbedaan `=` dan `==`?
8. Apa yang terjadi jika semua kondisi `if-elif` bernilai salah?
9. Apakah Mini FAQ Bot sudah termasuk AI yang benar-benar belajar? Jelaskan.

---

## Referensi

- [The Python Tutorial — An Informal Introduction](https://docs.python.org/3/tutorial/introduction.html)
- [The Python Tutorial — `if` Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Elements of AI](https://www.elementsofai.com/) — kursus pengantar AI gratis

---

## Navigasi

| ← Sebelumnya | Berikutnya → |
|:---|:---|
| [Modul 01 — Pengenalan DAI & Setup Python](../01-pengenalan-dai-setup-python/README.md) | [Modul 03 — List, Dictionary & Looping](../03-list-dictionary-looping/README.md) |
