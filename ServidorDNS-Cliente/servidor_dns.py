# servidor_dns.py
import socket

HOST = "127.0.0.1"
PORT = 8053

dns_records = {
    "miweb.com": "127.0.0.1",
    "test.com": "127.0.0.1",
    "miftp.com": "127.0.0.1"
}

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"Servidor DNS activo en {HOST}:{PORT}")

while True:
    data, addr = server_socket.recvfrom(1024)
    
    domain = data.decode(errors="ignore").strip()
    print(f"Consulta DNS: {domain}")
    
    ip = dns_records.get(domain, "0.0.0.0")
    
    server_socket.sendto(ip.encode(), addr)
