kabel = int(input("Bitte geb die Anzahl der Kabel ein: "))
switches = 1
benutzt = 0
while benutzt + (switches - 1) <= kabel:
    benutzt = benutzt + (switches - 1)
    switches = switches + 1
print("Anzahl vollvermaschter Switches:", switches - 1) 
