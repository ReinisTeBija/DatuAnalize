import csv


## 1-2 uzd

##with open("63_pasaule.csv", mode='r', encoding='utf-8') as f:
 ##   lasitajs = list(csv.DictReader(f))

##for rinda in lasitajs:
  ##  print(int(rinda["id"].strip()))


##pasaules_karte = {}

## for rinda in lasitajs:
 ##   id_skaitlis = int(rinda["id"].strip())
 ##   pasaules_karte[id_skaitlis] = rinda

## print(pasaules_karte[2]["teksts"])
## print(len(pasaules_karte))


### print(int(" 2 "), " 2 " == "2"))
### .strip() vajag, jo tas salidzina tekstu, bet atstarpes ietekmē salīdzināšanu. int() atstarpes ignorē.



### 3 uzd

with open("63_pasaule.csv", mode='r', encoding='utf-8') as f:
    rindas = list(csv.DictReader(f))

mekle = 0

for rinda in rindas:
    mekle += 1

    if int(rinda["id"].strip()) == 3:
        print(rinda["teksts"])
        break

print("Meklēto rindu atrada pēc", mekle, "reizem.")

pasaules_karte = {}

for rinda in rindas:
   id_skaitlis = int(rinda["id"].strip())
   pasaules_karte[id_skaitlis] = rinda

print(pasaules_karte[3]["teksts"])

### saraksts ir labaks secibam vai lai pec kartas izietu cauri elementu sarakstam.