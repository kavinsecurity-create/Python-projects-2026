ips = [
    "192.168.1.10",
    "10.0.0.5",
    "192.168.1.25",
    "8.8.8.8",
    "10.0.0.15"
]


for ip in ips:
    if ip.startswith("192.168"):
        print(f"Internal IP : {ip}")