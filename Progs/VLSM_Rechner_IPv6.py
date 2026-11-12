import ipaddress
import math
import re


def parse_network(text: str):
    text = text.strip()
    if "/" not in text:
        raise ValueError("Bitte IPv6-CIDR nutzen, z.B. 2001:db8:10::/48")
    ip_text, prefix_text = text.split("/", 1)
    prefix = int(prefix_text)
    if not 0 <= prefix <= 128:
        raise ValueError("IPv6-Präfix muss zwischen 0 und 128 liegen.")
    network = ipaddress.ip_network(f"{ip_text}/{prefix}", strict=False)
    return network


def parse_host_list(raw_text: str):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Bitte mindestens eine Host-Anzahl eingeben.")

    parts = re.split(r"[\s,]+", cleaned)
    values = []
    for part in parts:
        if not part:
            continue
        number = int(part)
        if number <= 0:
            raise ValueError("Host-Anzahlen müssen größer als 0 sein.")
        values.append(number)

    if not values:
        raise ValueError("Es wurden keine gültigen Zahlen gefunden.")
    return values


def host_count_to_prefix(hosts: int) -> int:
    if hosts <= 0:
        raise ValueError("Die Anzahl der Hosts muss größer als 0 sein.")
    if hosts == 1:
        return 128
    prefix = 128 - math.ceil(math.log2(hosts))
    return max(0, prefix)


def int_to_ip6(value: int) -> str:
    return str(ipaddress.IPv6Address(value))


def calculate_vlsm(base_network: ipaddress.IPv6Network, required_hosts):
    sorted_requirements = sorted(
        enumerate(required_hosts),
        key=lambda item: item[1],
        reverse=True,
    )

    current = int(base_network.network_address)
    results = []

    for original_index, host_count in sorted_requirements:
        subnet_prefix = host_count_to_prefix(host_count)
        subnet_size = 1 << (128 - subnet_prefix)

        network_int = current
        last_int = network_int + subnet_size - 1
        first_usable = network_int + 1 if subnet_prefix < 128 else network_int
        last_usable = last_int if subnet_prefix < 128 else last_int

        results.append(
            {
                "index": original_index + 1,
                "hosts_needed": host_count,
                "prefix": subnet_prefix,
                "network": network_int,
                "last_address": last_int,
                "first_usable": first_usable,
                "last_usable": last_usable,
            }
        )

        current += subnet_size

    return results


def print_results(base_network: ipaddress.IPv6Network, results):
    print("\nIPv6-VLSM-Ergebnis")
    print("-" * 140)
    print(f"Basisnetz: {base_network}")
    print(f"{'Subnetz':<8} {'Hosts':>8} {'CIDR':>6} {'Netzwerk':>24} {'Letzte Adresse':>24} {'Erster nutzbar':>24} {'Letzter nutzbar':>24}")
    print("-" * 140)

    for item in results:
        print(
            f"{item['index']:<8} "
            f"{item['hosts_needed']:>8} "
            f"{item['prefix']:>5} "
            f"{int_to_ip6(item['network']):>24} "
            f"{int_to_ip6(item['last_address']):>24} "
            f"{int_to_ip6(item['first_usable']):>24} "
            f"{int_to_ip6(item['last_usable']):>24}"
        )

    print("\nHinweis: IPv6 kennt kein Broadcast wie IPv4. Der wichtigste Vergleichspunkt ist die Netz-/Subnetzgrenze und die erste/letzte nutzbare Adresse.")
    print("-" * 140)


def run_rechner():
    print("\nWillkommen zum IPv6-VLSM-Rechner!")
    print("Bitte gib das Basisnetz in CIDR-Form ein, z.B. 2001:db8:10::/48")

    try:
        while True:
            try:
                network_input = input("Basisnetz: ").strip()
                base_network = parse_network(network_input)
                break
            except ValueError as error:
                print(f"Fehler: {error}")

        subnet_count = int(input("Anzahl der Subnetze: ").strip())
        if subnet_count <= 0:
            raise ValueError("Die Anzahl der Subnetze muss größer als 0 sein.")

        while True:
            try:
                choice = input("Möchtest du die Subnetze (1) als Liste eingeben oder (2) einzeln anlegen? ").strip()
                if choice == "1":
                    raw_hosts = input("Host-Anzahlen für die Subnetze (z.B. 50 20 10): ").strip()
                    requirements = parse_host_list(raw_hosts)
                    if len(requirements) != subnet_count:
                        raise ValueError("Die Anzahl der Werte stimmt nicht mit der Anzahl der Subnetze überein.")
                    break
                if choice == "2":
                    requirements = []
                    for i in range(1, subnet_count + 1):
                        while True:
                            try:
                                hosts = int(input(f"Hosts für Subnetz {i}: ").strip())
                                if hosts <= 0:
                                    raise ValueError
                                break
                            except ValueError:
                                print("Bitte gib eine gültige Zahl größer als 0 ein.")
                        requirements.append(hosts)
                    break
                print("Bitte 1 oder 2 wählen.")
            except ValueError as error:
                print(f"Fehler: {error}")

        print("\nBerechne IPv6-VLSM-Subnetze...\n")
        results = calculate_vlsm(base_network, requirements)
        print_results(base_network, results)
    except EOFError:
        print("\nEingabe abgebrochen. Programm beendet.")


if __name__ == "__main__":
    run_rechner()
