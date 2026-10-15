PC1=str(input("Bitte geben sie den Netzwerknamen von PC1 ein: "))
PC2=str(input("Bitte geben sie den Netzwerknamen von PC2 ein: "))
if len(PC1) > 15 or len(PC2) > 15:
    print("Netzwerkname zu lang")
else:
    if len(PC1) > len(PC2):
        print("Name" ,PC1, "ist länger")
    elif len(PC1) < len(PC2):
        print("Name" ,PC2, "ist länger")
    else:
        print("Die Namen haben die selbe Länge")
