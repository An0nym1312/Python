lagerbestand = {"Patchkabel Cat 6": 0,
                "SSD 1 TB": 5,
                "USB Maus": 3,
                "Netzteil 650W": 1,
                "Tastatur": 0,
                "RAM Module 16 GB": 4,
                "Tonerkatusche": 7,
                "SFP-Modul": 0}

print("Die folgenden Artikel sind derzeit nicht auf Lager und müssen nachbestellt werden:")
for artikel, bestand in lagerbestand.items():
    if bestand == 0:
        print(f"- {artikel}: Bitte nachbestellen")

print("\nBitte geben Sie den Namen des Artikels zu dem Sie den Lagerbestand sehen möchten: ")
article_name = input()

if article_name in lagerbestand:
    if lagerbestand[article_name] == 0:
        print(f"{article_name} ist nicht auf Lager. Bitte bestellen Sie es.")
    else:
        print(f"Der Lagerbestand von {article_name} beträgt {lagerbestand[article_name]}.")
else:
    print("Artikel nicht gefunden.")
