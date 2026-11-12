import math
import re


def ip_to_int(ip: str) -> int:
    parts = ip.split(".")
    if len(parts) != 4:
        raise ValueError(f"Ungültige IPv4-Adresse: {ip}")

    value = 0
    for part in parts:
        if not part.isdigit():
            raise ValueError(f"Ungültiger Oktettwert in: {ip}")
        number = int(part)
        if not 0 <= number <= 255:
            raise ValueError(f"Oktett außerhalb des Bereichs: {part}")
        value = (value << 8) | number
    return value


def int_to_ip(value: int) -> str:
    return ".".join(str((value >> shift) & 255) for shift in (24, 16, 8, 0))


def prefix_to_mask(prefix: int) -> int:
    if not 0 <= prefix <= 32:
        raise ValueError("CIDR-Präfix muss zwischen 0 und 32 liegen.")
    if prefix == 0:
        return 0
    return ((0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF)


def mask_to_dotted(mask: int) -> str:
    return ".".join(str((mask >> shift) & 255) for shift in (24, 16, 8, 0))


def block_size(prefix: int) -> int:
    return 2 ** (32 - prefix)


def host_count_to_prefix(hosts: int) -> int:
    if hosts <= 0:
        raise ValueError("Die Anzahl der Hosts muss größer als 0 sein.")
    if hosts == 1:
        return 32
    if hosts == 2:
        return 31

    needed = hosts + 2
    prefix = 32 - math.ceil(math.log2(needed))
    return max(0, prefix)


def parse_network(text: str):
    if "/" not in text:
        raise ValueError("Bitte CIDR-Notation nutzen, z.B. 192.168.1.0/24")

    ip_text, prefix_text = text.split("/", 1)
    if not ip_text:
        raise ValueError("IP-Adresse fehlt.")

    prefix = int(prefix_text)
    if not 0 <= prefix <= 32:
        raise ValueError("CIDR-Präfix muss zwischen 0 und 32 liegen.")

    base_ip = ip_to_int(ip_text)
    mask = prefix_to_mask(prefix)
    network = base_ip & mask
    return network, prefix


def parse_host_list(raw_text: str):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Bitte mindestens eine Host-Anzahl eingeben.")

    parts = re.split(r"[\s,]+", cleaned)
    values = []
    for part in parts:
        if not part:
            continue
        try:
            number = int(part)
        except ValueError as exc:
            raise ValueError(f"Ungültige Zahl: {part}") from exc
        if number <= 0:
            raise ValueError("Host-Anzahlen müssen größer als 0 sein.")
        values.append(number)

    if not values:
        raise ValueError("Es wurden keine gültigen Zahlen gefunden.")
    return values


def calculate_vlsm(base_network: int, base_prefix: int, required_hosts):
    sorted_requirements = sorted(
        enumerate(required_hosts),
        key=lambda item: item[1],
        reverse=True,
    )

    current = base_network
    results = []

    for original_index, host_count in sorted_requirements:
        subnet_prefix = host_count_to_prefix(host_count)
        subnet_size = block_size(subnet_prefix)

        network = current
        broadcast = network + subnet_size - 1

        if subnet_prefix < 31:
            first_usable = network + 1
            last_usable = broadcast - 1
            usable_hosts = subnet_size - 2
        elif subnet_prefix == 31:
            first_usable = network
            last_usable = broadcast
            usable_hosts = 2
        else:
            first_usable = network
            last_usable = broadcast
            usable_hosts = 1

        results.append(
            {
                "index": original_index + 1,
                "hosts_needed": host_count,
                "prefix": subnet_prefix,
                "network": network,
                "broadcast": broadcast,
                "first_usable": first_usable,
                "last_usable": last_usable,
                "usable_hosts": usable_hosts,
                "subnet_size": subnet_size,
                "subnet_mask_int": prefix_to_mask(subnet_prefix),
            }
        )

        current += subnet_size

    return results


def print_summary(base_network: int, base_prefix: int, results):
    total_ips = sum(item["subnet_size"] for item in results)
    total_usable = sum(item["usable_hosts"] for item in results)
    base_ip = int_to_ip(base_network)

    print("\nZusammenfassung")
    print("-" * 100)
    print(f"Basisnetz: {base_ip}/{base_prefix}")
    print(f"Anzahl Subnetze: {len(results)}")
    print(f"Gesamtadresse im VLSM-Bereich: {total_ips}")
    print(f"Gesamt nutzbare Hosts: {total_usable}")
    print("-" * 100)

    print(f"{'Subnetz':<8} {'Hosts':>8} {'CIDR':>6} {'Mask':>16} {'Netzwerk':>18} {'Broadcast':>18} {'Bereich':>28}")
    print("-" * 100)

    for item in results:
        subnet_mask = mask_to_dotted(item["subnet_mask_int"])
        range_text = f"{int_to_ip(item['first_usable'])} - {int_to_ip(item['last_usable'])}"
        print(
            f"{item['index']:<8} "
            f"{item['hosts_needed']:>8} "
            f"{item['prefix']:>5} "
            f"{subnet_mask:>15} "
            f"{int_to_ip(item['network']):>15} "
            f"{int_to_ip(item['broadcast']):>15} "
            f"{range_text:>28}"
        )

    print("-" * 100)


def print_detailed_subnets(results):
    print("\nDetaillierte Subnetz-Angaben")
    print("-" * 100)

    for item in results:
        subnet_mask = mask_to_dotted(item["subnet_mask_int"])
        print(f"Subnetz {item['index']}")
        print(f"  Bedarf: {item['hosts_needed']} Hosts")
        print(f"  CIDR: /{item['prefix']}")
        print(f"  Subnetzmaske: {subnet_mask}")
        print(f"  Netzwerk: {int_to_ip(item['network'])}")
        print(f"  Broadcast: {int_to_ip(item['broadcast'])}")
        print(f"  Erster nutzbarer Host: {int_to_ip(item['first_usable'])}")
        print(f"  Letzter nutzbarer Host: {int_to_ip(item['last_usable'])}")
        print(f"  Nutzbare Hosts: {item['usable_hosts']}")
        print(f"  Gesamte Adressen im Subnetz: {item['subnet_size']}")
        print(f"  Bereich: {int_to_ip(item['first_usable'])} - {int_to_ip(item['last_usable'])}")
        print()

    print("-" * 100)


def prompt_for_network():
    while True:
        try:
            text = input("Basisnetz (CIDR, z.B. 192.168.1.0/24): ").strip()
            return parse_network(text)
        except ValueError as error:
            print(f"Fehler: {error}")


def prompt_for_hosts(subnetz_anzahl: int):
    host_liste = []
    for i in range(1, subnetz_anzahl + 1):
        while True:
            try:
                value = int(input(f"Hosts für Subnetz {i}: ").strip())
                if value <= 0:
                    raise ValueError("Die Zahl muss größer als 0 sein.")
                host_liste.append(value)
                break
            except ValueError as error:
                print(f"Fehler: {error}")
    return host_liste


def prompt_for_multi_hosts():
    while True:
        try:
            text = input("Host-Anzahlen (z.B. 50 20 10 oder 50,20,10): ").strip()
            values = parse_host_list(text)
            return values
        except ValueError as error:
            print(f"Fehler: {error}")


def berechne_vlsm():
    base_network, base_prefix = prompt_for_network()

    while True:
        try:
            subnetz_anzahl = int(input("Anzahl der benötigten Subnetze: ").strip())
            if subnetz_anzahl <= 0:
                raise ValueError("Die Anzahl muss größer als 0 sein.")
            break
        except ValueError as error:
            print(f"Fehler: {error}")

    print("\nMöchtest du die Host-Anzahlen einzeln eingeben oder als Liste?\n(Bitte an Broadcast-Adresse, Gateway und Netzwerk denken)\n1) Einzel eingeben\n2) Liste eingeben")
    while True:
        try:
            mode = input("Deine Wahl: ").strip()
            if mode == "1":
                host_liste = prompt_for_hosts(subnetz_anzahl)
                break
            if mode == "2":
                host_liste = prompt_for_multi_hosts()
                if len(host_liste) != subnetz_anzahl:
                    print(f"Du hast {len(host_liste)} Werte eingegeben, aber {subnetz_anzahl} Subnetze benötigt.")
                    continue
                break
            print("Bitte 1 oder 2 eingeben.")
        except EOFError:
            print("\nEingabe beendet. Programm wird geschlossen.")
            return

    print("\nBerechne VLSM-Subnetze...\n")
    results = calculate_vlsm(base_network, base_prefix, host_liste)
    print_summary(base_network, base_prefix, results)
    print_detailed_subnets(results)


def main():
    print("Willkommen zum VLSM-Rechner!")
    print("IPv4-VLSM-Calculator mit Subnetz-Übersicht und Detailansicht.")

    while True:
        print("\nMenü")
        print("1) VLSM berechnen")
        print("2) Beenden")

        try:
            auswahl = input("Deine Wahl: ").strip()
        except EOFError:
            print("\nEingabe beendet. Programm wird geschlossen.")
            break

        if auswahl == "1":
            berechne_vlsm()
        elif auswahl == "2":
            print("Auf Wiedersehen! :)")
            break
        else:
            print("Bitte 1 oder 2 eingeben.")


if __name__ == "__main__":
    main()

