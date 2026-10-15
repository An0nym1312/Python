bitmuster = input("Bitmuster eingeben: ")
bitmuster = bitmuster.upper().replace(" ", "")
if bitmuster == bitmuster[::-1]: #Sequenz-Slicing-Syntax
    print("symmetrisch")
else:
    print("nicht symmetrisch")
