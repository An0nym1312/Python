import math
import random
import re
import time
from datetime import datetime
from pathlib import Path


random.seed()

NETWORK_POOL = [
    "10.0.0.0",
    "10.10.0.0",
    "10.20.0.0",
    "10.100.0.0",
    "10.200.0.0",
    "172.16.0.0",
    "172.20.0.0",
    "172.30.0.0",
    "172.31.0.0",
    "172.64.0.0",
    "172.80.0.0",
    "172.100.0.0",
    "192.0.2.0",
    "192.168.0.0",
    "192.168.10.0",
    "192.168.20.0",
    "192.168.50.0",
    "192.168.100.0",
    "198.51.100.0",
    "203.0.113.0",
]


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


def host_count_to_prefix(hosts: int, subnet_type: str = "normal") -> int:
    if hosts <= 0:
        raise ValueError("Die Anzahl der Hosts muss größer als 0 sein.")

    overhead = 3 if subnet_type == "normal" else 2
    needed = hosts + overhead

    if needed == 1:
        return 32
    if needed == 2:
        return 31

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
        values.append({"hosts": number, "type": "normal"})

    if not values:
        raise ValueError("Es wurden keine gültigen Zahlen gefunden.")
    return values


def parse_host_list_with_types(raw_text: str):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Bitte mindestens eine Host-Anzahl eingeben.")

    parts = re.split(r"[\s,]+", cleaned)
    values = []
    for part in parts:
        if not part:
            continue
        lower = part.lower()
        if lower.endswith("p2p"):
            hosts = int(lower[:-3])
            subnet_type = "p2p"
        elif lower.endswith("router"):
            hosts = int(lower[:-6])
            subnet_type = "p2p"
        else:
            hosts = int(part)
            subnet_type = "normal"
        if hosts <= 0:
            raise ValueError("Host-Anzahlen müssen größer als 0 sein.")
        values.append({"hosts": hosts, "type": subnet_type})

    if not values:
        raise ValueError("Es wurden keine gültigen Zahlen gefunden.")
    return values


def calculate_vlsm(base_network: int, base_prefix: int, required_hosts):
    normalized = []
    for item in required_hosts:
        if isinstance(item, dict):
            normalized.append(item)
        else:
            normalized.append({"hosts": item, "type": "normal"})

    sorted_requirements = sorted(
        enumerate(normalized),
        key=lambda item: item[1]["hosts"],
        reverse=True,
    )

    current = base_network
    results = []

    for original_index, item in sorted_requirements:
        host_count = item["hosts"]
        subnet_type = item.get("type", "normal")
        subnet_prefix = host_count_to_prefix(host_count, subnet_type)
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
                "subnet_type": subnet_type,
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
    print("-" * 140)
    print(f"Basisnetz: {base_ip}/{base_prefix}")
    print(f"{'Subnetz':<8} {'Typ':<10} {'Hosts':>8} {'CIDR':>6} {'Netzwerk':>18} {'Broadcast':>18} {'Gateway':>18} {'Erster nutzbar':>18} {'Letzter nutzbar':>18}")
    print("-" * 140)

    for item in results:
        gateway = item['first_usable']
        print(
            f"{item['index']:<8} "
            f"{item['subnet_type']:<10} "
            f"{item['hosts_needed']:>8} "
            f"{item['prefix']:>5} "
            f"{int_to_ip(item['network']):>15} "
            f"{int_to_ip(item['broadcast']):>15} "
            f"{int_to_ip(gateway):>15} "
            f"{int_to_ip(item['first_usable']):>15} "
            f"{int_to_ip(item['last_usable']):>15}"
        )

    print("\nHinweis: Bei normalen Netzen braucht man zusätzlich +3 (Netzwerk, Broadcast, Gateway).")
    print("Bei Router-zu-Router-Verbindungen gilt +2 (Netzwerk, Broadcast).")
    print("-" * 140)


def generate_random_network(prefix: int) -> int:
    base_ip = ip_to_int(random.choice(NETWORK_POOL))
    mask = prefix_to_mask(prefix)
    return base_ip & mask


def generate_task() -> dict:
    while True:
        base_prefix = random.randint(22, 27)
        base_network = generate_random_network(base_prefix)
        subnet_count = random.randint(3, 5)
        required_hosts = [random.randint(10, 180) for _ in range(subnet_count)]

        subnet_prefixes = [host_count_to_prefix(host_count) for host_count in required_hosts]
        total_needed = sum(block_size(prefix) for prefix in subnet_prefixes)
        total_available = block_size(base_prefix)

        if total_needed <= total_available:
            return {
                "base_network": base_network,
                "base_prefix": base_prefix,
                "required_hosts": required_hosts,
                "task_id": datetime.now().strftime("%Y%m%d%H%M%S") + str(random.randint(100, 999)),
            }


def format_task(task: dict) -> str:
    lines = []
    lines.append("VLSM-Aufgabe")
    lines.append("=" * 60)
    lines.append(f"Basisnetz: {int_to_ip(task['base_network'])}/{task['base_prefix']}")
    lines.append(f"Anzahl der benötigten Subnetze: {len(task['required_hosts'])}")
    lines.append("Erforderliche Hosts pro Subnetz:")
    for index, hosts in enumerate(task["required_hosts"], start=1):
        lines.append(f"  {index}. {hosts} Hosts")
    lines.append("")
    lines.append("Aufgabe: ")
    lines.append("- Teile das Basisnetz mit VLSM so auf, dass jedes Subnetz genau genug Adressen für die angegebenen Hosts bekommt.")
    lines.append("- Gib für jedes Subnetz die passende CIDR-Notation, das Netzwerk, den Broadcast und den nutzbaren Bereich an.")
    lines.append("- Nutze die Reihenfolge von den größten zu den kleinsten Anforderungen.")
    lines.append("=" * 60)
    return "\n".join(lines)


def format_solution(task: dict) -> str:
    results = calculate_vlsm(task["base_network"], task["base_prefix"], task["required_hosts"])
    lines = []
    lines.append("Lösung")
    lines.append("-" * 60)
    for item in results:
        lines.append(
            f"Subnetz {item['index']}: "
            f"{item['hosts_needed']} Hosts -> /{item['prefix']} | "
            f"Netzwerk {int_to_ip(item['network'])} | "
            f"Broadcast {int_to_ip(item['broadcast'])} | "
            f"Nutzbar {int_to_ip(item['first_usable'])} bis {int_to_ip(item['last_usable'])}"
        )
    lines.append("-" * 60)
    return "\n".join(lines)


def save_task_document(tasks: list[dict]) -> Path:
    folder = Path(__file__).resolve().parent / "VLSM_Aufgaben"
    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = folder / f"VLSM_Aufgaben_{timestamp}.txt"

    content = [
        "VLSM-Aufgabensammlung",
        "=" * 80,
        "",
        f"Erstellt am: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}",
        "",
    ]

    for index, task in enumerate(tasks, start=1):
        content.append(f"Aufgabe {index}")
        content.append("-" * 60)
        content.append(format_task(task))
        content.append("")
        content.append("Lösungsplatz: ")
        content.append("-" * 60)
        content.append("")

    file_path.write_text("\n".join(content), encoding="utf-8")
    return file_path


def run_rechner():
    print("\nWillkommen zum VLSM-Rechner!")
    print("Bitte gib das Basisnetz in CIDR-Form ein, z.B. 192.168.1.0/24")
    print("Hinweis: Normale Netze = Hosts +3, Router-zu-Router = Hosts +2")
    print("(Netzwerk, Broadcast und Gateway sind dabei wichtig)")

    while True:
        try:
            network_input = input("Basisnetz: ").strip()
            base_network, base_prefix = parse_network(network_input)
            break
        except ValueError as error:
            print(f"Fehler: {error}")

    while True:
        try:
            subnet_count = int(input("Anzahl der Subnetze: ").strip())
            if subnet_count <= 0:
                raise ValueError
            break
        except ValueError:
            print("Bitte gib eine gültige Zahl größer als 0 ein.")

    while True:
        try:
            choice = input("Möchtest du die Subnetze (1) als Liste eingeben oder (2) einzeln anlegen? ").strip()
            if choice == "1":
                raw_hosts = input("Host-Anzahlen für die Subnetze (z.B. 50 20 10): ").strip()
                requirements = parse_host_list(raw_hosts)
                if len(requirements) != subnet_count:
                    raise ValueError("Die Anzahl der eingetragenen Werte passt nicht zur Anzahl der Subnetze.")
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
                    while True:
                        subnet_type = input(f"Typ für Subnetz {i} (normal / p2p): ").strip().lower()
                        if subnet_type in {"normal", "n"}:
                            subnet_type = "normal"
                            break
                        if subnet_type in {"p2p", "router", "r"}:
                            subnet_type = "p2p"
                            break
                        print("Bitte normal oder p2p eingeben.")
                    requirements.append({"hosts": hosts, "type": subnet_type})
                break
            print("Bitte 1 oder 2 wählen.")
        except ValueError as error:
            print(f"Fehler: {error}")

    print("\nBerechne VLSM-Subnetze...\n")
    results = calculate_vlsm(base_network, base_prefix, requirements)
    print_results(base_network, base_prefix, results)


def run_aufgabenmodus():
    while True:
        try:
            task_count = int(input("Wie viele Aufgaben möchtest du erzeugen? ").strip())
            if task_count <= 0:
                raise ValueError
            break
        except ValueError:
            print("Bitte gib eine gültige Zahl größer als 0 ein.")

    tasks = [generate_task() for _ in range(task_count)]
    document_path = save_task_document(tasks)
    print(f"\nDokument erstellt: {document_path}")

    for index, task in enumerate(tasks, start=1):
        print(f"\n=== Aufgabe {index} von {len(tasks)} ===")
        print("\n" + format_task(task))
        start_time = time.perf_counter()
        print("Timer gestartet. Wenn du fertig bist, antworte mit ja.")

        while True:
            try:
                solved = input("Hast du die Aufgabe gelöst? (ja/nein): ").strip().lower()
                if solved in {"ja", "j", "yes", "y"}:
                    elapsed = time.perf_counter() - start_time
                    minutes = int(elapsed // 60)
                    seconds = elapsed % 60
                    print("\n" + format_solution(task))
                    print(f"\nVerbrauchte Zeit: {minutes} Minuten und {seconds:.2f} Sekunden")
                    break
                if solved in {"nein", "n", "no"}:
                    elapsed = time.perf_counter() - start_time
                    minutes = int(elapsed // 60)
                    seconds = elapsed % 60
                    print(f"Du hast {minutes} Minuten und {seconds:.2f} Sekunden gearbeitet, aber noch nicht gelöst.")
                    print("Versuche die Aufgabe noch einmal und antworte dann mit ja, wenn du fertig bist.")
                    continue
                print("Bitte antworte nur mit ja oder nein.")
            except EOFError:
                print("Eingabe abgebrochen.")
                return


def main():
    print("VLSM-Trainingsprogramm")
    print("1 = VLSM automatisch berechnen")
    print("2 = Aufgabe selbst lösen mit Zeit")
    print("3 = Programm beenden")

    while True:
        choice = input("\nDeine Auswahl: ").strip().lower()

        if choice in {"1", "berechnen", "rechnen", "auto"}:
            run_rechner()
        elif choice in {"2", "aufgabe", "task", "selbst", "zeit"}:
            run_aufgabenmodus()
        elif choice in {"3", "ende", "exit", "beenden", "q"}:
            print("Programm beendet.")
            break
        else:
            print("Bitte wähle 1, 2 oder 3.")

        print("\nVLSM-Trainingsprogramm")
        print("1 = VLSM automatisch berechnen")
        print("2 = Aufgabe selbst lösen mit Zeit")
        print("3 = Programm beenden")


if __name__ == "__main__":
    main()
