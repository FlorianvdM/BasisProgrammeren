import os

script_dir = os.path.dirname(os.path.abspath(__file__))
bestand_pad = os.path.join(script_dir, "namen.txt")
resultaat_pad = os.path.join(script_dir, "resultaat.txt")


with open(bestand_pad, 'r', encoding='utf-8') as bestand:
    regels = bestand.readlines()
    regels = [regel.strip() for regel in regels if regel.strip() != ""]
    aantal_regels = len(regels)  

for naam in regels:
    print(f"Hallo {naam}")

with open(resultaat_pad, 'w', encoding='utf-8') as f:
    f.write(f"Aantal namen = {aantal_regels}")
