# 04 — Menulis ke CSV: mencatat pertanyaan yang belum bisa dijawab
# Hasilnya menjadi bahan FAQ baru (berguna di Pertemuan "Kumpulkan FAQ").

import csv

pertanyaan = input("Pertanyaan yang belum terjawab: ")
nama = input("Nama penanya (boleh dikosongkan): ")

# mode "a" = append: menambah di akhir file tanpa menghapus isi lama
with open("belum_terjawab.csv", "a", encoding="utf-8", newline="") as file:
    penulis = csv.writer(file)
    penulis.writerow([pertanyaan, nama])

print("Tersimpan di belum_terjawab.csv")
