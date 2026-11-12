def has_uppercase(text):
    return any(ch.isupper() for ch in text)


def has_lowercase(text):
    return any(ch.islower() for ch in text)


def contains_digit(text):
    return any(ch.isdigit() for ch in text)


def contains_special_char(text):
    return any(not ch.isalnum() for ch in text)


def pwsicherheit(password):
    punkte = 0
    zeichen = set()

    if len(password) >= 8:
        punkte += 1
    if has_uppercase(password) and has_lowercase(password):
        punkte += 1

    for ch in password:
        zeichen.add(ch)

    if len(zeichen) > 8:
        punkte += 1
    if contains_digit(password):
        punkte += 1
    if contains_special_char(password):
        punkte += 1

    return punkte


print("Passwort-Legitimität prüfen")
print("Bitte geben Sie ein Passwort ein, um seine Legitimität zu überprüfen.")
password = input("Passwort: ")
punkte = pwsicherheit(password)

if punkte < 2:
    print("Das Passwort ist unsicher.")
    print("Bitte wählen Sie ein stärkeres Passwort, das mindestens 8 Zeichen lang ist, Groß- und Kleinbuchstaben, Zahlen und Sonderzeichen enthält.")
elif punkte < 4:
    print("Das Passwort ist schon ganz gut.")
    print("Es wird empfohlen, ein stärkeres Passwort zu wählen, das mindestens 8 Zeichen lang ist, Groß- und Kleinbuchstaben, Zahlen und Sonderzeichen enthält.")
else:
    print("Das Passwort ist sehr sicher.")
    print(f"Punkte: {punkte}")
