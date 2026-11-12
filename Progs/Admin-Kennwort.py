zugang=0
admin="Adm1n!2025"
kennwort=str(input("Bitte geben sie das Admin-Kennwort ein: "))
if kennwort==admin:
    zugang=1
if zugang==1:
    print("Welcome Home Sir")
else:
    print("Acces denied")
