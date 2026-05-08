import socket

HOST = "127.0.0.1"
PORT = 5500

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#SOCKET.AF_INET significa que se úsara una IPv4
servidor.bind((HOST,PORT))
servidor.listen(1)

print("Servidor activo, esperando conexión...")

conexion,direccion = servidor.accept()
print(f"Cliente conectado desde {direccion}")

mensaje = conexion.recv(1024).decode("utf-8")
print(f"Mensaje recibido: {mensaje}")

conexion.close()
servidor.close()
