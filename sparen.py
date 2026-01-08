import json
import os

DATA_FILE = "data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {"goal": "", "target": 0, "saved": 0}


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


def show_status(data):
    print("\n--- Spaardoel ---")
    print(f"Doel: {data['goal']}")
    print(f"Doelbedrag: €{data['target']}")
    print(f"Gespaard: €{data['saved']}")
    print(f"Nodig: €{data['target'] - data['saved']}\n")


def main():
    data = load_data()

    while True:
        print("=== SparenStapVoorStap ===")
        print("1. Spaardoel instellen")
        print("2. Geld toevoegen")
        print("3. Overzicht bekijken")
        print("4. Afsluiten")

        choice = input("Kies een optie: ")

        if choice == "1":
            data["goal"] = input("Wat is je spaardoel? ")
            data["target"] = int(input("Wat is het doelbedrag (€)? "))
            data["saved"] = 0
            save_data(data)
            print("Spaardoel opgeslagen.\n")

        elif choice == "2":
            amount = int(input("Hoeveel wil je toevoegen (€)? "))
            data["saved"] += amount
            save_data(data)
            print("Bedrag toegevoegd.\n")

        elif choice == "3":
            show_status(data)

        elif choice == "4":
            print("Tot ziens 👋")
            break

        else:
            print("Ongeldige keuze.\n")


if __name__ == "__main__":
    main()






#test
