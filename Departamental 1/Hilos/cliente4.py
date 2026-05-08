import socket
import threading
import json

HOST = "127.0.0.1"
PORT = 6003

def recibir_mensajes(sock):
    while True:
        datos = sock.recv(1024)
        if not datos:
            break
        mensaje = json.loads(datos.decode())
        print(f"{mensaje ['Usuario']}: {mensaje['Texto']}")

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

Usuario = input("Nombre de usuario: ")

threading.Thread(target=recibir_mensajes, args=(cliente,),daemon=True).start()

while True:
    texto = input()
    mensaje = {
        "Usuario": Usuario,
        "Texto": texto
    }
    cliente.sendall(json.dumps(mensaje).encode())
    