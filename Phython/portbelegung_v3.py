patchfeld = [["o" for _ in range(24)] for _ in range(12)]

print("Patchfeld  Ports 1-24")
for i in range(12):
    print(f"PF{i + 1:02d}    " + " ".join(patchfeld[i]))

while True:
    auswahl = input("\nPort belegen (0), Beenden (1): ")

    if auswahl == "1":
        print("Programm beendet.")
        break

    elif auswahl == "0":
        feld = int(input("Patchfeld (1-12): "))
        port = int(input("Port (1-24): "))

        if feld < 1 or feld > 12 or port < 1 or port > 24:
            print("Ungültige Eingabe!")

        elif patchfeld[feld - 1][port - 1] == "x":
            print("Dieser Port ist bereits belegt!")

        else:
            patchfeld[feld - 1][port - 1] = "x"
            print("Port belegt.")

        print("\nPatchfeld  Ports 1-24")
        for i in range(12):
            print(f"PF{i + 1:02d}    " + " ".join(patchfeld[i]))

    else:
        print("Ungültige Auswahl!")