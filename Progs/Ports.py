ports = {"20": "FTP (Daten)", "21": "FTP (Steuerung)", "22": "SSH", "23": "Telnet", "25": "SMTP", "53": "DNS", "80": "HTTP", "110": "POP3", "143": "IMAP", "443": "HTTPS", "465": "SMTPS", "587": "SMTP (Submission)", "993": "IMAPS", "995": "POP3S", "3306": "MySQL", "3389": "RDP", "5432": "PostgreSQL", "5900": "VNC", "8080": "HTTP (Alternative)", "8443": "HTTPS (Alternative)"}

print("Bitte geben Sie einen Port ein: ")
port = input()

if port in ports:
    print(f"Port {port}: {ports[port]}")
else:
    print("Port nicht gefunden.")