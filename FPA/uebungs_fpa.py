from pathlib import Path

csv_candidates = [
    Path(__file__).parent / "produkte.csv",
]

csv_path = next((path for path in csv_candidates if path.exists()), None)

if csv_path is None:
    print("Datei nicht gefunden")
    raise SystemExit(1)

produktliste = {}

with csv_path.open("r", encoding="utf-8") as stream:
    for eintrag in stream:
        produkt = eintrag.strip().split(";")
        if len(produkt) != 2:
            continue

        name, menge = produkt
        produktliste[name] = produktliste.get(name, 0) + int(menge)

print("Produktliste: ")
for produkt, menge in produktliste.items():
    print(f"{produkt} -> {menge}")