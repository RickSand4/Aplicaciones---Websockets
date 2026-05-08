import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5500

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("Intentando conectar con el servidor...")
cliente.connect((SERVER_IP, SERVER_PORT))

mensaje = "Hola, servidor, conexión establecida correctamente"
cliente.send(mensaje.encode("utf-8"))

cliente.close()