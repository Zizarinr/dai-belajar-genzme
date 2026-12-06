# 02 — Mengubah isi CSV menjadi dictionary FAQ

import csv

faq = {}  # dictionary kosong, akan diisi dari file

with open("faq.csv", encoding="utf-8") as file:
    pembaca = csv.DictReader(file)   # baris pertama dipakai sebagai nama kolom

    for baris in pembaca:
        # baris berbentuk dictionary, contoh:
        # {"kata_kunci": "dai", "kategori": "organisasi", "jawaban": "..."}
        kunci = baris["kata_kunci"]
        faq[kunci] = baris["jawaban"]

print("Jumlah FAQ:", len(faq))

for kunci in faq:
    print(kunci, "→", faq[kunci])
