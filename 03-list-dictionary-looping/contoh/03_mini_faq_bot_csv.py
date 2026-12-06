# 03 — Mini FAQ Bot v2.5: data FAQ dari CSV + pencarian dengan looping
# Tambah FAQ cukup dengan menambah baris di faq.csv, tanpa mengubah kode.

import csv

faq = {}

with open("faq.csv", encoding="utf-8") as file:
    for baris in csv.DictReader(file):
        faq[baris["kata_kunci"]] = baris["jawaban"]

print("=== MINI FAQ BOT DAI ===")
print("Topik yang saya kenal:", ", ".join(faq))

pertanyaan = input("Tanyakan sesuatu: ").lower()

jawaban = "Maaf, saya belum memiliki jawaban."

# Tidak perlu if-elif panjang: cek setiap kata kunci satu per satu
for kunci in faq:
    if kunci in pertanyaan:
        jawaban = faq[kunci]
        break   # berhenti di kata kunci pertama yang cocok

print(jawaban)
