from pathlib import Path
 
dateiname = input("Bitte geben Sie den Dateinamen ein: ")
 
basisordner = Path(__file__).parent
dateipfad = basisordner / dateiname
 
try:
    with open(dateipfad, 'r') as datei:
        letters = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0, "F": 0, "G": 0, "H": 0, "I": 0, "J": 0, "K": 0, "L": 0, "M": 0, "N": 0, "O": 0, "P": 0, "Q": 0, "R": 0, "S": 0, "T": 0, "U": 0, "V": 0, "W": 0, "X": 0, "Y": 0, "Z": 0}
        table = datei.readlines()
        print(table)

        for g in table:
            if g[0].upper() in letters:
                letters[g[0].upper()] += 1

        table.sort
        print(table)
        print(letters)
 
except FileNotFoundError:
    print(f"Die Datei '{dateiname}' wurde nicht gefunden.")
except Exception as e:
    print(f"Ein Fehler ist aufgetreten: {e}")