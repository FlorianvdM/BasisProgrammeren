# Week 02 - Control Flow (if-statements en booleans)

# === Uitleg ===
# Met 'if' kun je beslissingen maken in je programma.

# === Oefening 1 ===
# Vraag de gebruiker om een leeftijd met input() en print of iemand mag stemmen (18 jaar en ouder).
leeftijd = int(input("Hoe oud ben je? "))

if leeftijd >= 18:
    print("je bent ouder dan 18, je mag nu gaan stemmen")
else:
    print("Je moet nog even wachten voordat je mag stemmen")

# === Oefening 2 ===
# Maak een script dat controleert of een getal positief, negatief of nul is.
getal = int(input("voer een getal in: "))

if getal > 0:
    print("het getal is positief")
if getal < 0:
    print("het getal is negatief")
if getal == 0:
    print("Het getal is nul")

# === Reflectie ===
# Wat was lastig aan het werken met beslissingen in de code?
# --- Alle leestekens er achter typen en op de goede plek zetten. 

# Schrijf op wat je nog wilt leren over if-statements.
# --- Gebruiken in grotere codes