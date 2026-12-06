# 05 — Bonus: membaca FAQ dari file JSON
# JSON bentuknya mirip dictionary Python, sehingga langsung menjadi dictionary.

import json

with open("faq.json", encoding="utf-8") as file:
    faq = json.load(file)

print(type(faq))   # <class 'dict'>

for kunci in faq:
    print(kunci, "→", faq[kunci])
