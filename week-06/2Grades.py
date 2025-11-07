import csv

cijfers = []

try:
    with open("week-06/cijfers.csv", newline="") as bestand:
        for regel in csv.DictReader(bestand):
            cijfer = float(regel["cijfer"])
            cijfers.append(cijfer)
            print(f"{regel['naam']} heeft het cijfer {cijfer} voor {regel['opdracht']} bij het vak {regel['vak']}")

    if cijfers:
        gemiddelde = sum(cijfers) / len(cijfers)
        with open("week-06/gemiddelde.csv", "w") as f:
            f.write(f"Gemiddelde cijfer = {gemiddelde:.2f}")

except FileNotFoundError:
     print("Het bronbestand is niet gevonden!")