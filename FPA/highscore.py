import csv
import random
from pathlib import Path

CSV_FILE = Path(__file__).with_name("highscores.csv")


def erstelle_highscore_datei():
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as datei:
            writer = csv.writer(datei)
            writer.writerow(["Name", "Versuche"])


def lade_highscores():
    erstelle_highscore_datei()
    highscore_liste = []

    with CSV_FILE.open("r", newline="", encoding="utf-8") as datei:
        reader = csv.DictReader(datei)
        for zeile in reader:
            name = (zeile.get("Name") or "").strip()
            versuche = zeile.get("Versuche")
            if name and versuche is not None:
                try:
                    highscore_liste.append((name, int(versuche)))
                except ValueError:
                    continue

    return sorted(highscore_liste, key=lambda eintrag: eintrag[1])


def speichere_highscore(name, versuche):
    with CSV_FILE.open("a", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei)
        writer.writerow([name, versuche])


def zeige_highscores():
    highscore_liste = lade_highscores()
    print("\n--- Highscore ---")
    if not highscore_liste:
        print("Noch keine Einträge!")
    else:
        for platz, (name, versuche) in enumerate(highscore_liste[:10], start=1):
            print(f"{platz}. {name} - {versuche} Versuche")
    print("----------------")


def rate_zahl():
    zielzahl = random.randint(1, 1000)
    max_versuche = 10

    print("\nIch habe mir eine Zahl zwischen 1 und 100 gedacht.")
    print(f"Du hast {max_versuche} Versuche.")

    for versuch in range(1, max_versuche + 1):
        while True:
            try:
                eingabe = int(input(f"Versuch {versuch}/{max_versuche}: "))
                break
            except ValueError:
                print("Bitte gib nur eine Zahl ein!")

        if eingabe < zielzahl:
            print("Zu niedrig!")
        elif eingabe > zielzahl:
            print("Zu hoch!")
        else:
            print(f"Richtig! Du hast die Zahl in {versuch} Versuchen erraten.")
            return versuch

    print(f"Leider verloren! Die Zahl war {zielzahl}.")
    return None


def main():
    print("=== Zahlenratespiel ===")

    while True:
        name = input("Wie heißt du? ").strip() or "Spieler"
        versuche = rate_zahl()

        if versuche is not None:
            speichere_highscore(name, versuche)

        zeige_highscores()

        erneut = input("Nochmal spielen? (j/n): ").strip().lower()
        if erneut not in ("j", "ja", "y", "yes"):
            print("Bis zum nächsten Mal!")
            break


if __name__ == "__main__":
    main()
