patchfeld = [["o" for _ in range(24)] for _ in range(12)]

def anzeigen():
    print("\nPatchfeld  Ports 1-24")
    for i in range(12):
        print(f"PF{i + 1:02d}    " + " ".join(patchfeld[i]))

# Grundbelegung anzeigen
anzeigen()

while True:
    print("\nPort belegen (0), Beenden (1)")
    auswahl = input("Ihre Auswahl: ")

    if auswahl == "1":
        print("Programm beendet.")
        break

    elif auswahl == "0":
        try:
            feld = int(input("Patchfeld (1-12): "))
            port = int(input("Port (1-24): "))

            if not 1 <= feld <= 12 or not 1 <= port <= 24:
                print("Ungültiges Patchfeld oder ungültiger Port.")
                continue

            if patchfeld[feld - 1][port - 1] == "x":
                print("Dieser Port ist bereits belegt!")
            else:
                patchfeld[feld - 1][port - 1] = "x"
                print("Port belegt.")

            anzeigen()

        except ValueError:
            print("Bitte geben Sie gültige Zahlen ein.")

    else:
        print("Ungültige Auswahl.")


