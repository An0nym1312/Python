offene_ports = [21, 22, 25, 53, 80, 110, 123, 143, 443, 3306, 3389]

gesuchter_port = int(input("Bitte geben Sie den gesuchten Port ein: "))

if gesuchter_port in offene_ports:
    position = offene_ports.index(gesuchter_port) + 1
    print(f"Port {gesuchter_port} steht an der {position}. Stelle in der Liste.")
else:
    print(f"Port {gesuchter_port} ist nicht in der Liste enthalten.")