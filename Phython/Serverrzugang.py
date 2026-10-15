code = [1, 2, 3, 4]

eingabe = []


for i in range(4):
    eingabe.append(int(input("Zahl eingeben: ")))
    
if code == eingabe:
    print("Zutritt gewährt")
else:
    print("Zutritt verweigert")