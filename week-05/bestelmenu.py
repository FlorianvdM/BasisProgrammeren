# lees challenge 5 in Canvas voor de opdracht
menu = {
        "pizza": 12.50,
        "pasta": 10.00,
        "salade": 8.50,
    }   

# Toon het menu
def toon_menu():
    print("---- Menu ----")
    print("pizza - €", menu["pizza"])
    print("pasta - €", menu["pasta"])
    print("salade - €", menu["salade"])

def bereken_totaal(bestelling):
    totaal = 0
    if "pizza" in bestelling:
        aantal = bestelling["pizza"]
        prijs = aantal * menu["pizza"]
        print("pizza x", aantal, "- €", prijs)
        totaal = totaal + prijs
 
    if "pasta" in bestelling:
        aantal = bestelling["pasta"]
        prijs = aantal * menu["pasta"]
        print("pasta x", aantal, "- €", prijs)
        totaal = totaal + prijs
 
    if "salade" in bestelling:
        aantal = bestelling["salade"]
        prijs = aantal * menu["salade"]
        print("salade x", aantal, "- €", prijs)
        totaal = totaal + prijs
 
    print("Eindbedrag: €", totaal)

# Vraag de gebruiker om een bestelling te plaatsen
def neem_bestelling():
    bestelling = {}
    while True:
        keuze = input("Wat wilt u bestellen?")
        if keuze == 'klaar':
            break
        if keuze == "pizza" or keuze == "pasta" or keuze == "salade":
            if keuze in bestelling:
                bestelling[keuze] = bestelling[keuze] + 1
            else:
                bestelling[keuze] = 1
        else:
            print("Sorry, dat gerecht staat niet op het menu.")
    return bestelling

def main():
    toon_menu()
    bestelling = neem_bestelling()
    bereken_totaal(bestelling)
main()