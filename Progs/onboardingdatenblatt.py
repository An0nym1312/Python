dateinname = input("Bitte vollständigen Namen eingeben:")

namelower = dateinname.lower()

try:  
    with open("C:/Users/Desktop/" + dateinname + ".txt", mode="wt", encoding="utf-8") as stream:  
        var1 = input("Bitte vollständigen Namen eingeben:")
        benutzername = var1.lower(separator=".")
        durchwahl = input("Bitte Durchwahl eingeben:")

    stream.write("Vorname Nachname: " + '\n' + var1 + '\n' + "Benutzername: " + '\n' + benutzername + '\n' + "Durchwahl:" + '\n' + durchwahl + '\n' )  

except Exception as ex:  
    print("Cannot open the file: ", ex)  