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


