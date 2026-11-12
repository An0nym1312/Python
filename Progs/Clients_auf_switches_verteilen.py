from pathlib import Path
import math

dateiname = input("Bitte geben Sie den Dateinamen ein: ")
ports_pro_switch = 4

basisordner = Path(__file__).parent
dateipfad = basisordner / dateiname

clients = []

try:
    with open(dateipfad, "r", encoding="utf-8") as datei:
        for zeile in datei:
            client = zeile.strip()
            if client:
                clients.append(client)

    anzahl_clients = len(clients)
    benoetigte_switches = math.ceil(anzahl_clients / ports_pro_switch) if anzahl_clients > 0 else 0

    print(f"Anzahl der Clients: {anzahl_clients}")
    print(f"Ports pro Switch: {ports_pro_switch}")
    print(f"Benötigte Switches: {benoetigte_switches}")

    if anzahl_clients == 0:
        print("Es wurden keine Clients gefunden.")
    elif benoetigte_switches == 0:
        print("Es ist kein Switch erforderlich.")

except FileNotFoundError:
    print(f"Die Datei '{dateiname}' wurde nicht gefunden.")
except Exception as e:
    print(f"Ein Fehler ist aufgetreten: {e}")