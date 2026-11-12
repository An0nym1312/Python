gesamt=int(input("Bitte geben sie ihren gesamten Speicher in GB ein: "))
belegt=int(input("Bitte geben sie ihren belegten Speicher in GB ein: "))
auslastung=(belegt/gesamt)*100
print("Die Auslastung beträgt" ,auslastung, "Prozent")
if auslastung < 50:
    print("Die Auslastung ist gering")
elif auslastung > 50 and auslastung < 75:
    print("Die Auslastung ist normal")
elif auslastung > 75 and auslastung < 90:
    print("Die Auslastung ist hoch")
elif auslastung > 90:
    print("Die Auslastung ist kritisch")
    print("Bitte Dateien entfernen")
