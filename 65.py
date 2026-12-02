import json

with open("65_scores.json", mode='r', encoding='utf-8') as f:
    top = json.load(f)

kopa = 0

for ieraksts in top:
    kopa += ieraksts["punkti"]

print("Kopā punkti:", kopa)

videjais = kopa / len(top)
print(f"Vidējais punktu skaits: {videjais:.1f}")

vardu_skaits = {}

for ieraksts in top:
    vards = ieraksts["vards"]
    if vards not in vardu_skaits:
        vardu_skaits[vards] = 0
    vardu_skaits[vards] += 1

for vards, skaits_vardam in vardu_skaits.items():
    print(vards, skaits_vardam)


statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}
lielakais = max(statistika, key=statistika.get)

for vieta, skaits in statistika.items():
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins}")

print("Populārākā vieta:", lielakais)
print("Izvēļu skaits: ", statistika[lielakais])
kopejais_sk = sum(statistika.values())

procenti = statistika[lielakais] / kopejais_sk * 100
print(f"Procenti: {procenti:.1f}%")

### Mežu izvēlējās 58%~ spēlētāju = populārākā vieta.
### Ieteiktu pielikt vel vietas. Supply and demand sistema; jo vairak izveles bus, jo vairak tas bus izkliedetakas.
### secinājums ir no skaitļiem, kas ir definēti statistika.

### Skaitlis pie vieta: nosaka cik daudz vieta tiek atvēlēta tekstam.