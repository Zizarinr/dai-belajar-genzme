# DAI Bootcamp — Pertemuan 2
## AI dari Nol: Memahami Artificial Intelligence

**Durasi:** 90 menit  
**Target:** Mahasiswa pemula  
**Fokus:** AI literacy, contoh nyata, cara kerja umum, manfaat, keterbatasan, dan hubungan AI dengan industri.

---

## 1. Tujuan Pembelajaran

Setelah pertemuan ini, peserta mampu:

- Menjelaskan AI dengan bahasa sendiri.
- Menyebutkan contoh AI dalam kehidupan sehari-hari.
- Membedakan program biasa dan sistem AI secara umum.
- Memahami hubungan data, training, model, input, dan output.
- Menjelaskan AI, Machine Learning, Deep Learning, NLP, Computer Vision, dan Generative AI secara sederhana.
- Menjelaskan manfaat, risiko, dan keterbatasan AI.
- Memahami mengapa hasil AI harus diverifikasi.

> Pertemuan ini bukan untuk menghafal seluruh istilah AI, tetapi untuk membangun peta besar dan rasa ingin tahu.

---

## 2. Pembukaan: Mengapa Kita Belajar AI?

Pada pertemuan pertama, kita telah:

- Menyiapkan environment belajar.
- Membuat repository GitHub.
- Menulis program Python dengan `print()`.
- Melakukan commit dan push.

Sekarang kita mulai memahami bidang yang dipelajari DAI: **Artificial Intelligence**.

Pertanyaan pembuka:

- Siapa yang pernah memakai ChatGPT?
- Mengapa YouTube dapat merekomendasikan video?
- Apakah kalkulator termasuk AI?
- Apakah jawaban AI selalu benar?

Pesan utama:

> Kita tidak hanya ingin menjadi pengguna AI. Kita ingin memahami AI dan secara bertahap belajar membangun solusi yang memanfaatkannya.

---

## 3. Apa Itu Artificial Intelligence?

Artificial Intelligence atau AI adalah bidang ilmu komputer yang berusaha membuat sistem mampu melakukan tugas yang biasanya membutuhkan kemampuan manusia, misalnya:

- Mengenali pola.
- Memahami bahasa.
- Menganalisis informasi.
- Membuat prediksi.
- Menghasilkan teks, gambar, suara, atau kode.

AI bukan berarti komputer memiliki kesadaran atau berpikir persis seperti manusia. AI bekerja melalui metode, data, model, dan sistem yang dikembangkan manusia.

### Contoh kemampuan AI

| Kemampuan | Contoh |
|---|---|
| Pengenalan gambar | Mendeteksi wajah atau objek |
| Pemrosesan bahasa | Chatbot dan penerjemah |
| Prediksi | Rekomendasi video atau produk |
| Generasi konten | Membuat teks, gambar, suara, atau kode |
| Pengenalan suara | Mengubah suara menjadi teks |

---

## 4. Program Biasa vs Sistem AI

### Program berbasis aturan

```python
nilai = 80

if nilai >= 75:
    print("Lulus")
else:
    print("Tidak lulus")
```

Program tersebut mengikuti aturan yang ditulis langsung oleh programmer.

### Sistem AI

Sistem AI dapat menggunakan model yang dikembangkan dari data untuk melakukan prediksi, klasifikasi, atau menghasilkan output.

| Program biasa | Sistem AI |
|---|---|
| Aturan ditulis secara langsung | Model dapat mempelajari pola dari data |
| Cocok untuk aturan yang jelas | Cocok untuk pola yang sulit ditulis manual |
| Output mengikuti logika yang dibuat | Output dapat bersifat probabilistik dan tidak selalu pasti |
| Tidak otomatis belajar dari penggunaan | Model dapat ditingkatkan melalui data atau pelatihan |

> Tidak semua sistem otomatis adalah AI. Kalkulator dan program `if-else` sederhana tidak otomatis menjadi AI.

Aplikasi modern dapat menggabungkan aturan biasa dan komponen AI.

---

## 5. Cabang dan Istilah Penting dalam AI

### Artificial Intelligence

Istilah paling luas untuk bidang dan teknik yang memungkinkan komputer menjalankan tugas yang berkaitan dengan kecerdasan.

### Machine Learning

Pendekatan yang memungkinkan sistem mempelajari pola dari data untuk melakukan prediksi atau tugas tertentu.

Contoh: deteksi spam, rekomendasi, prediksi harga, dan klasifikasi data.

### Deep Learning

Bagian dari Machine Learning yang menggunakan jaringan saraf dengan banyak lapisan. Banyak digunakan untuk gambar, suara, bahasa, dan sistem generatif.

### Natural Language Processing (NLP)

Bidang yang berfokus pada pemrosesan bahasa manusia oleh komputer.

Contoh: chatbot, penerjemah, analisis sentimen, ringkasan, dan speech-to-text.

### Computer Vision

Bidang yang berfokus pada pemrosesan informasi visual.

Contoh: pengenalan wajah, deteksi objek, OCR, dan pemeriksaan kualitas gambar.

### Generative AI

Sistem AI yang dapat menghasilkan konten baru berdasarkan pola yang dipelajari dan input yang diberikan.

Output dapat berupa teks, gambar, suara, video, atau kode.

### Gambaran hubungan

```text
Artificial Intelligence
└── Machine Learning
    └── Deep Learning
        └── Banyak sistem Generative AI modern
```

Diagram ini adalah penyederhanaan. Kategori AI dapat saling tumpang tindih.

---

## 6. Bagaimana AI Belajar?

Gambaran umum:

```text
Data
  ↓
Training / Pelatihan
  ↓
Model
  ↓
Input Baru
  ↓
Prediksi atau Output
```

### Data

Informasi yang digunakan untuk melatih, menguji, atau menjalankan sistem. Data dapat berupa teks, gambar, suara, angka, atau dokumen.

### Training

Proses pengembangan atau penyesuaian model menggunakan data dan metode tertentu.

### Model

Struktur komputasi yang digunakan untuk menghasilkan prediksi atau output.

### Input dan output

- **Input:** informasi yang diberikan kepada sistem.
- **Output:** hasil yang diberikan sistem.

Contoh:

```text
Input  : "Kapan pendaftaran mahasiswa baru?"
Output : Jawaban dari sistem chatbot
```

Kualitas output dipengaruhi oleh model, data, instruksi, konteks, dan konfigurasi sistem.

---

## 7. Contoh AI dalam Kehidupan Sehari-hari

### Rekomendasi video

Sistem dapat memanfaatkan riwayat tontonan, pencarian, dan interaksi untuk menyusun rekomendasi.

### Face unlock

Sistem dapat menggunakan computer vision atau pengenalan biometrik untuk memeriksa kesesuaian wajah.

### Penerjemah

Sistem memproses bahasa untuk mengubah teks dari satu bahasa ke bahasa lain.

### Filter spam

Sistem mengklasifikasikan pesan berdasarkan pola yang ditemukan pada data.

### Chatbot

Chatbot dapat digunakan untuk FAQ, customer service, panduan, dan layanan informasi.

---

## 8. Bagaimana Chatbot Bekerja?

Tidak semua chatbot memiliki cara kerja yang sama.

### Chatbot berbasis aturan

```text
Pertanyaan pengguna
        ↓
Pencocokan aturan atau kata kunci
        ↓
Jawaban yang telah disiapkan
```

**Kelebihan:** mudah dikontrol dan cocok untuk FAQ terstruktur.  
**Kekurangan:** sulit menangani banyak variasi bahasa dan konteks.

### Chatbot berbasis model bahasa

Menggunakan model bahasa untuk memproses input dan menghasilkan respons.

**Kelebihan:** lebih fleksibel dalam memahami variasi bahasa.  
**Kekurangan:** dapat menghasilkan jawaban salah, memerlukan pengujian, dan dapat membutuhkan biaya API atau sumber daya komputasi.

### Pendekatan bertahap untuk DAI

```text
Pertanyaan pengguna
        ↓
Pemeriksaan FAQ atau aturan
        ↓
Jika ditemukan → Jawaban terverifikasi
        ↓
Jika tidak ditemukan → Fallback atau proses AI
```

DAI sebaiknya memahami sistem FAQ sederhana terlebih dahulu sebelum menggunakan AI yang lebih kompleks.

---

## 9. Istilah Generative AI

### Prompt

Instruksi atau input yang diberikan kepada model AI.

```text
Jelaskan Python untuk mahasiswa pemula dengan bahasa sederhana.
```

### Context

Informasi yang tersedia bagi sistem, seperti percakapan, dokumen, instruksi, atau data aplikasi.

### Hallucination

Kondisi ketika AI menghasilkan informasi yang terdengar meyakinkan tetapi salah, tidak didukung sumber, atau dibuat-buat.

Contoh:

- Referensi yang tidak ada.
- Fungsi pemrograman yang dibuat-buat.
- Jadwal tanpa sumber.
- Fakta yang belum diverifikasi.

### API

Mekanisme yang memungkinkan satu aplikasi berkomunikasi dengan layanan lain.

```text
Aplikasi Python
      ↓
Request ke API AI
      ↓
Layanan AI memproses request
      ↓
Response kembali ke aplikasi
```

API akan dipelajari lebih lanjut setelah fondasi Python lebih kuat.

---

## 10. Manfaat AI

AI dapat membantu:

- Menghemat waktu.
- Menyusun dan menganalisis informasi.
- Mendukung pembelajaran.
- Membantu customer service.
- Mengotomatisasi pekerjaan berulang.
- Membantu pengembangan software.
- Membuka peluang produk dan layanan baru.

AI adalah alat bantu. Pengguna tetap bertanggung jawab untuk memeriksa hasil dan memahami risiko.

---

## 11. Keterbatasan dan Risiko AI

### Output tidak selalu benar

AI dapat menghasilkan jawaban salah, tidak lengkap, atau tidak sesuai konteks.

### Bias

Hasil dapat dipengaruhi oleh data, metode pelatihan, atau cara sistem digunakan.

### Privasi

Jangan sembarangan memasukkan password, data pribadi, dokumen rahasia, atau data orang lain tanpa izin.

### Ketergantungan

Menyalin output tanpa memahami isinya dapat mengurangi proses belajar dan kemampuan berpikir.

### Keamanan

Aplikasi AI dapat menghadapi risiko seperti prompt injection, kebocoran data, penyalahgunaan akses, dan output berbahaya.

> Gunakan AI untuk membantu berpikir dan bekerja, bukan untuk menghentikan proses berpikir.

---

## 12. AI dan Dunia Industri

| Bidang | Contoh penggunaan |
|---|---|
| Pendidikan | Tutor digital dan ringkasan materi |
| Bisnis | Customer service dan rekomendasi |
| Pemerintahan | Pengolahan dokumen dan layanan informasi |
| Software | Bantuan coding, testing, dan dokumentasi |
| Industri kreatif | Draft teks, gambar, audio, dan video |
| Kesehatan | Analisis citra dan dukungan administratif |

Arah DAI saat ini paling dekat dengan:

- AI Application Development.
- Chatbot Development.
- AI Automation.
- Backend dan API Integration.

Jalur Machine Learning Engineer atau AI Researcher memerlukan materi tambahan seperti matematika, statistik, machine learning, deep learning, dan evaluasi model.

---

## 13. Aktivitas Kelas

### Aktivitas 1 — Temukan AI di sekitar kita

Dalam kelompok, temukan tiga contoh teknologi yang menggunakan atau diduga menggunakan AI.

Untuk setiap contoh, jawab:

1. Apa teknologinya?
2. Apa input-nya?
3. Apa output-nya?
4. Apa manfaatnya?
5. Apa keterbatasannya?

### Aktivitas 2 — AI atau bukan?

Diskusikan contoh berikut:

1. Kalkulator sederhana.
2. Program `print("Hello World")`.
3. Sistem rekomendasi video.
4. Program `if-else` untuk kelulusan.
5. Chatbot berbasis model bahasa.
6. Sistem pengenalan wajah.

Peserta harus menjelaskan alasan, bukan hanya menjawab ya atau tidak.

### Aktivitas 3 — Periksa jawaban AI

Pemateri menampilkan jawaban AI yang mengandung kesalahan. Peserta menjawab:

- Apakah jawaban terdengar meyakinkan?
- Bagaimana cara memeriksanya?
- Sumber apa yang dapat digunakan?
- Apa risikonya jika langsung dipercaya?

---

## 14. Rundown 90 Menit

| Durasi | Kegiatan |
|---|---|
| 10 menit | Review pertemuan pertama dan pembukaan |
| 25 menit | Materi AI dari nol |
| 20 menit | Contoh dan demo AI nyata |
| 20 menit | Aktivitas kelompok |
| 10 menit | Quiz singkat |
| 5 menit | Kesimpulan dan tugas |

Jangan menjelaskan slide terus-menerus. Sisipkan pertanyaan atau aktivitas setiap 15–20 menit.

---

## 15. Quiz Singkat

1. Apa yang dimaksud dengan AI?
2. Sebutkan dua contoh AI.
3. Apa perbedaan program berbasis aturan dan Machine Learning?
4. Apa fungsi data dalam sistem AI?
5. Apa yang dimaksud dengan model?
6. Apa hubungan Machine Learning dan Deep Learning?
7. Apa hubungan NLP dengan chatbot?
8. Apa itu Generative AI?
9. Mengapa hasil AI perlu diverifikasi?
10. Apakah semua program otomatis adalah AI? Jelaskan.

### Jawaban inti

1. Bidang atau teknik untuk membuat sistem menjalankan tugas yang berkaitan dengan kemampuan kecerdasan.
2. Contoh: chatbot, rekomendasi video, face unlock, penerjemah, atau filter spam.
3. Program berbasis aturan mengikuti aturan langsung; ML mempelajari pola dari data.
4. Data digunakan untuk melatih, menguji, atau menjalankan sistem.
5. Struktur komputasi yang menghasilkan prediksi atau output.
6. Deep Learning adalah bagian dari ML yang menggunakan jaringan saraf berlapis.
7. NLP membantu komputer memproses bahasa manusia.
8. AI yang menghasilkan konten seperti teks, gambar, suara, video, atau kode.
9. Karena AI dapat menghasilkan informasi yang salah atau tidak lengkap.
10. Tidak. Otomatisasi sederhana tidak selalu menggunakan AI.

---

## 16. Tugas GitHub

Buat file:

```text
week-02-ai-literacy/
└── ai-observation.md
```

Isi:

```markdown
# AI Observation

## Contoh 1
- Nama teknologi:
- Masalah yang dibantu:
- Input:
- Output:
- Manfaat:
- Keterbatasan:

## Contoh 2
- Nama teknologi:
- Masalah yang dibantu:
- Input:
- Output:
- Manfaat:
- Keterbatasan:

## Contoh 3
- Nama teknologi:
- Masalah yang dibantu:
- Input:
- Output:
- Manfaat:
- Keterbatasan:

## Refleksi
- Hal yang paling menarik:
- Hal yang masih membingungkan:
- Pertanyaan yang ingin saya pelajari:
```

---

## 17. Checkpoint

- [ ] Bisa menjelaskan AI dengan bahasa sendiri.
- [ ] Bisa menyebutkan tiga contoh AI.
- [ ] Memahami perbedaan umum program biasa dan AI.
- [ ] Memahami istilah AI, ML, Deep Learning, NLP, dan Generative AI.
- [ ] Memahami hubungan data, training, model, input, dan output.
- [ ] Menyebutkan dua keterbatasan AI.
- [ ] Memahami pentingnya verifikasi.
- [ ] Menyelesaikan tugas observasi AI.
- [ ] Mengunggah dokumentasi ke GitHub.

---

## 18. Penutup

AI bukan hanya chatbot dan bukan teknologi yang selalu benar. AI adalah bidang luas yang mencakup rekomendasi, pengenalan gambar, pemrosesan bahasa, prediksi, dan pembuatan konten.

Alur belajar DAI:

```text
Memahami AI
    ↓
Dasar programming
    ↓
Chatbot dan data
    ↓
Sistem sederhana
    ↓
Integrasi API atau AI
    ↓
Testing dan dokumentasi
```

> Kita tidak harus memahami seluruh AI hari ini. Kita cukup memahami fondasinya dan mulai membangun rasa ingin tahu.

---

## 19. Catatan untuk Pemateri

### Lakukan

- Gunakan bahasa sederhana.
- Pakai contoh yang dekat dengan mahasiswa.
- Beri pertanyaan dan aktivitas secara berkala.
- Pastikan istilah dijelaskan sebelum lanjut.
- Beri ruang bagi peserta yang lambat memahami.

### Hindari

- Matematika neural network yang mendalam.
- Sejarah AI yang terlalu panjang.
- Terlalu banyak istilah tanpa contoh.
- Menganggap semua peserta sudah memahami AI.
- Langsung masuk ke API atau coding kompleks.
- Menyampaikan bahwa AI selalu benar atau pasti menggantikan manusia.

**Pesan akhir:** Kita tidak perlu memahami seluruh AI dalam satu malam. Kita sedang membangun fondasi untuk belajar dan membuat aplikasi AI secara bertahap.
