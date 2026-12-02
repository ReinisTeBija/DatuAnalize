import json

def ielade_jautajumus(fails="66_jautaumi.json"):
    with open(fails, mode='r', encoding='utf-8') as f:
        return json.load(f)

jautajumi = ielade_jautajumus()
print(f"Ielādēti: {len(jautajumi)} jautājumi.")