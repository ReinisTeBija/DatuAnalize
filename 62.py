import csv

with open("62_pasaule.csv", mode='r', encoding='utf-8') as f:
    rindas = list(csv.DictReader(f))

visi_id = []

for rinda in rindas:
        visi_id.append(rinda["id"])

for rinda in rindas:
    if rinda["merkis_a"] not in visi_id:
        print("Mērķis neeksistē:", rinda["merkis_a"])

### Ja nomaina uz piem 99, output ir error, jo nav 99 id.