import random
import time
from datetime import datetime
from pathlib import Path

from VLSM_Rechner_IPv6 import calculate_vlsm, host_count_to_prefix, int_to_ip6, parse_network


random.seed()


def generate_random_network(prefix: int):
    base = random.choice([
        "2001:db8:10::",
        "2001:db8:20::",
        "2001:db8:30::",
        "2001:db8:40::",
        "2001:db8:100::",
        "fd00:abcd::",
    ])
    return parse_network(f"{base}/{prefix}")


def generate_task() -> dict:
    while True:
        base_prefix = random.randint(40, 60)
        base_network = generate_random_network(base_prefix)
        subnet_count = random.randint(3, 5)
        required_hosts = [random.randint(10, 200000) for _ in range(subnet_count)]

        total_needed = 0
        for hosts in required_hosts:
            prefix = host_count_to_prefix(hosts)
            total_needed += 1 << (128 - prefix)

        if total_needed <= 1 << (128 - base_prefix):
            return {
                "base_network": base_network,
                "required_hosts": required_hosts,
                "task_id": datetime.now().strftime("%Y%m%d%H%M%S") + str(random.randint(100, 999)),
            }


def format_task(task: dict) -> str:
    lines = []
    lines.append("IPv6-VLSM-Aufgabe")
    lines.append("=" * 80)
    lines.append(f"Basisnetz: {task['base_network']}")
    lines.append(f"Anzahl der benötigten Subnetze: {len(task['required_hosts'])}")
    lines.append("Erforderliche Adressen pro Subnetz:")
    for index, hosts in enumerate(task["required_hosts"], start=1):
        lines.append(f"  {index}. {hosts} Adressen")
    lines.append("")
    lines.append("Aufgabe:")
    lines.append("- Teile das Basisnetz für IPv6 mit VLSM so auf, dass jedes Subnetz genügend Adressen für die benötigte Anzahl bekommt.")
    lines.append("- Gib für jedes Subnetz die passende Präfixlänge, das Netzwerk und den nutzbaren Bereich an.")
    lines.append("- Es gibt kein Broadcast wie bei IPv4. Nutze stattdessen das Subnetz und die letzten/nutzbaren Adressen.")
    lines.append("=" * 80)
    return "\n".join(lines)


def format_solution(task: dict) -> str:
    results = calculate_vlsm(task["base_network"], task["required_hosts"])
    lines = []
    lines.append("Lösung")
    lines.append("-" * 80)
    for item in results:
        lines.append(
            f"Subnetz {item['index']}: {item['hosts_needed']} Adressen -> /{item['prefix']} | "
            f"Netzwerk {int_to_ip6(item['network'])} | "
            f"Erster nutzbar {int_to_ip6(item['first_usable'])} | "
            f"Letzter nutzbar {int_to_ip6(item['last_usable'])}"
        )
    lines.append("-" * 80)
    return "\n".join(lines)


def save_task_document(tasks: list[dict]) -> Path:
    folder = Path(__file__).resolve().parent / "VLSM_Aufgaben_IPv6"
    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = folder / f"VLSM_Aufgaben_IPv6_{timestamp}.txt"

    content = [
        "IPv6-VLSM-Aufgabensammlung",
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
        content.append("Lösungsplatz:")
        content.append("-" * 60)
        content.append("")

    file_path.write_text("\n".join(content), encoding="utf-8")
    return file_path


def solve_task(task: dict):
    print("\n" + format_task(task))
    start_time = time.perf_counter()
    print("Timer gestartet. Wenn du fertig bist, antworte mit ja.")

    try:
        solved = input("Hast du die Aufgabe gelöst? (ja/nein): ").strip().lower()
    except EOFError:
        print("\nEingabe abgebrochen. Programm beendet.")
        raise SystemExit

    if solved not in {"ja", "j", "yes", "y"}:
        elapsed = time.perf_counter() - start_time
        minutes = int(elapsed // 60)
        seconds = elapsed % 60
        print(f"Du hast {minutes} Minuten und {seconds:.2f} Sekunden gearbeitet, aber noch nicht gelöst.")
        return

    elapsed = time.perf_counter() - start_time
    minutes = int(elapsed // 60)
    seconds = elapsed % 60
    print("\n" + format_solution(task))
    print(f"\nVerbrauchte Zeit: {minutes} Minuten und {seconds:.2f} Sekunden")


def run_aufgabenmodus():
    while True:
        try:
            task_count = int(input("Wie viele IPv6-Aufgaben möchtest du erzeugen? ").strip())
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
        solve_task(task)

    print("\nAlle IPv6-Aufgaben durchlaufen. Viel Erfolg beim Lernen!")


def main():
    print("IPv6-VLSM-Trainingsprogramm")
    print("1 = IPv6-Subnetze berechnen")
    print("2 = IPv6-Aufgabe selbst lösen mit Zeit")
    print("3 = Programm beenden")

    try:
        while True:
            choice = input("\nDeine Auswahl: ").strip().lower()

            if choice in {"1", "berechnen", "rechnen", "auto"}:
                import VLSM_Rechner_IPv6
                VLSM_Rechner_IPv6.run_rechner()
            elif choice in {"2", "aufgabe", "task", "selbst", "zeit"}:
                run_aufgabenmodus()
            elif choice in {"3", "ende", "exit", "beenden", "q"}:
                print("Programm beendet.")
                break
            else:
                print("Bitte wähle 1, 2 oder 3.")

            print("\nIPv6-VLSM-Trainingsprogramm")
            print("1 = IPv6-Subnetze berechnen")
            print("2 = IPv6-Aufgabe selbst lösen mit Zeit")
            print("3 = Programm beenden")
    except EOFError:
        print("\nEingabe abgebrochen. Programm beendet.")


if __name__ == "__main__":
    main()
