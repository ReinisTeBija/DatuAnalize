import json
import random

def ielade_jautajumus(fails="66_jautaumi.json"):
    with open(fails, mode='r', encoding='utf-8') as f:
        return json.load(f)
    
jautajumi = ielade_jautajumus()
print(f"Ielādēti: {len(jautajumi)} jautājumi.")

vards = input("Ievadi savu vārdu: ")
izvele = random.sample(jautajumi, 5)

punkti = 0

for j in izvele:
    print(j["teksts"])

    for nr, variants in enumerate(j["varianti"], 1):
        print(nr, variants)

    atbilde = int(input("Ievadi atbildi (1-3): ")) - 1

    if atbilde == j["pareizais"]:
        print("Pareizi!")
        punkti += 1
    else:
        print("Nepareizi!")

print(f"{vards}, Tu ieguvi {punkti} punktus no 5.")

with open("66_rezultati.csv", mode='a', encoding='utf-8', newline='') as fails:
    fails.write(f"{vards},{punkti}\n")

rezultati = []
with open("66_rezultati.csv", mode='r', encoding='utf-8') as fails:
    for rinda in fails:
        dati = rinda.strip().split(",")
        vards = dati[0]
        punkti = int(dati[1])
        rezultati.append((vards, punkti))

rezultati.sort(key=lambda x: x[1], reverse=True)

print("TOP 5 rezultāti:")

for nr, (vards, punkti) in enumerate(rezultati[:5], 1):
    print(f"{nr}. {vards} - {punkti} punkti")


