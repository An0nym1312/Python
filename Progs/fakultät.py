eingabe=int(input("Bitte geben sie die Anzahl der Server ein: "))
Server = eingabe
if Server == 0 or Server == 1: 
    ergebnis=1
else:
    ergebnis = 1
    while Server > 1:
        ergebnis=ergebnis*Server
        Server = Server-1
print(eingabe,"! = " ,ergebnis, " Reihenfolgen")
    