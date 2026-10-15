code = [1, 2, 3, 4]
eingabe = []

for i in range(4):
    zahl = int(input("Zahl eingeben: "))
    eingabe.append(zahl)
    
if code == eingabe:
    print("Zutritt gewährt")
else:
    print("Zutritt verweigert")