# cliente_integrado.py
import socket

DNS_IP = "127.0.0.1"
DNS_PORT = 8053
HTTP_PORT = 8080

domain = input("Dominio: ")

# -------- DNS --------
dns_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
dns_socket.sendto(domain.encode(), (DNS_IP, DNS_PORT))

ip, _ = dns_socket.recvfrom(1024)
ip = ip.decode()

print("IP resuelta:", ip)

if ip == "0.0.0.0":
    print("Dominio no encontrado")
    exit()

# -------- HTTP --------
http_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
http_socket.connect((ip, HTTP_PORT))

request = f"GET / HTTP/1.1\r\nHost: {domain}\r\n\r\n"
http_socket.send(request.encode())

response = http_socket.recv(4096).decode(errors="ignore")

print("\nRespuesta HTTP:\n")
print(response)

http_socket.close()
