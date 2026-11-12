from pathlib import Path

dateiname = input("Bitte geben Sie den Dateinamen ein: ")

basisordner = Path(__file__).parent
dateipfad = basisordner / dateiname

try:
    with open(dateipfad, 'r') as datei:
        zeichen = datei.read(1) 
        zaehler = 1 
        while zeichen != '':
            print(zeichen + " - ASCII: " + str(ord(zeichen)))
            zaehler +=1 
            zeichen = datei.read(1) 
    print("\nZeichen: " + str(zaehler)) 
except FileNotFoundError:
    print(f"Die Datei '{dateiname}' wurde nicht gefunden.")
except Exception as e:
    print(f"Ein Fehler ist aufgetreten: {e}")