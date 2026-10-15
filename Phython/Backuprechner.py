StartHours = int(input("Starting Time (hours): "))
StartMinutes = int(input("Starting Time (minutes): "))
Dauer = int(input("Event duration (hours): "))

Minuten=StartMinutes+Dauer
Stunden=int(Minuten/60)
Minuten=Minuten%60

EndHours=StartHours+Stunden
EndHours=EndHours%24

print("End: ",f"{EndHours:02d}",":",f"{Minuten}")


