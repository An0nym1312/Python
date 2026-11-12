def is_prime(zahl):
    if zahl <= 1:
        return False
    for i in range(2, zahl):
        if zahl % i == 0:
            return False
    return True

zahl = int(input("Bitte geben Sie eine Zahl ein: "))

print(f"Die Zahl {zahl} ist {'eine Primzahl' if is_prime(zahl) else 'keine Primzahl'}.")