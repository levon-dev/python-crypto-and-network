from scapy.all import IP, TCP, sr1

host = "127.0.0.1"
ports = [8000, 8080]

for port in ports:
    reply = sr1(
        IP(dst=host) / TCP(dport=port, flags="S"),
        timeout=1,
        verbose=0
    )

    if reply is None:
        print(f"{port}: ответа нет")
    elif reply.haslayer(TCP) and int(reply[TCP].flags) & 0x12 == 0x12:
        print(f"{port}: открыт")
    elif reply.haslayer(TCP) and int(reply[TCP].flags) & 0x04:
        print(f"{port}: закрыт")
    else:
        print(f"{port}: получен другой ответ")
