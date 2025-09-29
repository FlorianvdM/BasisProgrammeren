# De eerste 2 getallen.
num1 = int(input("Eerste getal: "))
num2 = int(input("Tweede getal: "))

# Wat wil je doen?
actie = input("Wat wil je doen? (+, -, *, /): ")

# Resultaat
match actie:
    case "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    case "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    case "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    case "/":
        print(f"{num1} / {num2} = {num1 / num2}")
    case _:
        print("Onbekende actie.")
