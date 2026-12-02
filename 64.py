import json


try: 
    with open("64_scores.json", mode='r', encoding='utf-8') as f:
        top = json.load(f)
except FileNotFoundError:
    top = []

print(top)

jauns = {"vards": "Drosmīgais", "punkti": 120}
top.append(jauns)

with open("64_scores.json", mode='w', encoding='utf-8') as f:
    json.dump(top, f, ensure_ascii=False, indent=4)

top.sort(key=lambda x: x["punkti"], reverse=True)

for nr, ieraksts in enumerate(top[:5], start=1):
    print(nr, ieraksts["vards"], ieraksts["punkti"])

    ## true = lielakais pt skaits pirmais
    ## false = mazākais pt skaits pirmais

top = top[:5]

with open("64_scores.json", mode='w', encoding='utf-8') as f:
    json.dump(top, f, ensure_ascii=False, indent=4)

### Error, fails scores neeksiste.
### izmanto "w", jo saglaba visu rezultatu sarakstu.
### top[:5] paņem vai nu 5 elementus vai tik daudz cik ierakstit zem 5.