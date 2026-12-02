import json

dati = {
    "vards": "Matīss",
    "punkti": 90,
    "materiali": ["soma", "zīmulis", "burtnīca"],
}

with open("61_dati.json", "r", encoding="utf-8") as f:
    ielade = json.load(f)

print(ielade["punkti"])

### palaižot kodu 2x, programma failu pārraksta katru reizi, rindu skaits nemainās.
### izmantojot, "a" vecās beigās tiek pievienota jauna rinda.
### izmanotojot "r" un neeksiste.txt, izmet error, jo fails neeksiste.
### indent=4 sakārto failu.
### izdzēšot ensure_ascii=False, latviešu burti parādās unicode.