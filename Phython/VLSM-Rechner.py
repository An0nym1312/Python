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
        number = int(part)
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
        first_usable = network + 1 if subnet_prefix < 31 else network
        last_usable = broadcast - 1 if subnet_prefix < 31 else broadcast
        usable_hosts = subnet_size - 2 if subnet_prefix < 31 else 2 if subnet_prefix == 31 else 1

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
                "subnet_mask": prefix_to_mask(subnet_prefix),
            }
        )

        current += subnet_size

    return results


def print_results(base_network: int, base_prefix: int, results):
    base_ip = int_to_ip(base_network)
    print("\nVLSM-Ergebnis")
    print("-" * 110)
    print(f"Basisnetz: {base_ip}/{base_prefix}")
    print(f"{'Subnetz':<8} {'Hosts':>8} {'CIDR':>6} {'Netzwerk':>18} {'Broadcast':>18} {'Erster nutzbar':>18} {'Letzter nutzbar':>18}")
    print("-" * 110)

    for item in results:
        print(
            f"{item['index']:<8} "
            f"{item['hosts_needed']:>8} "
            f"{item['prefix']:>5} "
            f"{int_to_ip(item['network']):>15} "
            f"{int_to_ip(item['broadcast']):>15} "
            f"{int_to_ip(item['first_usable']):>15} "
            f"{int_to_ip(item['last_usable']):>15}"
        )

    print("-" * 110)


def main():
    print("Willkommen zum VLSM-Rechner!")
    print("Bitte gib das Basisnetz in CIDR-Form ein, z.B. 192.168.1.0/24")

    while True:
        try:
            network_input = input("Basisnetz: ").strip()
            base_network, base_prefix = parse_network(network_input)
            break
        except ValueError as error:
            print(f"Fehler: {error}")

    while True:
        try:
            raw_hosts = input("Host-Anzahlen für die Subnetze (z.B. 50 20 10): ").strip()
            requirements = parse_host_list(raw_hosts)
            break
        except ValueError as error:
            print(f"Fehler: {error}")

    print("\nBerechne VLSM-Subnetze...\n")
    results = calculate_vlsm(base_network, base_prefix, requirements)
    print_results(base_network, base_prefix, results)


if __name__ == "__main__":
    main()