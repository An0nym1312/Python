ports = 25
patchfelder = 12
server = ['o'] * patchfelder

for i in range(patchfelder):
    server[i] = ['o'] * ports

for i in server:
    print(*i)    
    
pf = int(input("Bitte geben Sie das Patchfeld ein (1-12): "))
port = int(input("Bitte geben Sie den Port ein (1-25): "))

server[pf - 1][port - 1] = 'x'
for i in server:
    print(*i)


# if pf < 1 or pf > patchfelder or port < 1 or port > ports:
#     print("Ungültige Eingabe!")

# elif server[pf - 1][port - 1] == 'x':
#     print("Dieser Port ist bereits belegt!")

# else:
#     server[pf - 1][port - 1] = 'x'
#     print("Port belegt.")
