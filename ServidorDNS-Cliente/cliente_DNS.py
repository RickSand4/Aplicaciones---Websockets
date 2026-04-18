# cliente_dns.py
import socket

SERVER_IP = "127.0.0.1"
PORT = 8053

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

domain = input("Dominio: ")

client_socket.sendto(domain.encode(), (SERVER_IP, PORT))
response, _ = client_socket.recvfrom(1024)

print("IP:", response.decode())
