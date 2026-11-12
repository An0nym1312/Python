hostname = input("Hostname eingeben: ")

ascii_liste = []

for zeichen in hostname:
    ascii_liste.append(ord(zeichen))

print(ascii_liste)