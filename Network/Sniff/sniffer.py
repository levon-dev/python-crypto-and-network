from scapy.all import conf, sniff

# Укажите имя сетевого интерфейса
sniff(iface=conf.ifaces.dev_from_index(11), filter="tcp[tcpflags] == tcp-syn", prn=lambda p: p.summary())
