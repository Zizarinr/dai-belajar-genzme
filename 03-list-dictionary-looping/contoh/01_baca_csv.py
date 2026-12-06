# 01 — Membaca file CSV baris per baris
# Jalankan dari dalam folder "contoh":  python 01_baca_csv.py

import csv

with open("faq.csv", encoding="utf-8") as file:
    pembaca = csv.reader(file)

    for baris in pembaca:
        print(baris)   # setiap baris berupa LIST
