try:
    vname=input('Vorname')
    nname=input('Nachname')
    with open("H:/Python/datein/vornach.txt", mode="wt",encoding="utf-8") as steam:
       
        abteilung=input('abteilung')
        durch=input('durchfal')
        benutzer= f"{vname}.{nname}".lower()
        steam.write(f"{vname} {nname}\n")
        steam.write(f"Benuuzername {benutzer}\n")
        steam.write(f"{abteilung} {durch}\n")
        
except Exception as ex:
    print('Nope',ex,'isnt it fam:(')
