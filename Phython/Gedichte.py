from pathlib import Path

dateiname = input("Bitte geben Sie den Dateinamen ein: ")

basisordner = Path(__file__).parent
dateipfad = basisordner / dateiname

try 
    with open(dateipfad, 'r') as datei:
        inhalt = datei.read()
        print("Inhalt der Datei:")
        print(inhalt)
except FileNotFoundError:
    print(f"Die Datei '{dateiname}' wurde nicht gefunden.")
except Exception as e:
    print(f"Ein Fehler ist aufgetreten: {e}")