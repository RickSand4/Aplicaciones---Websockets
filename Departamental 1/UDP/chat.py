import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 7000
BUFFER_SIZE = 4096

cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

with open ("audio_prueba.wav","rb") as archivo:
    while True:
        datos = archivo.read(BUFFER_SIZE)
        if not datos:
            break
        cliente.sendto(datos, (SERVER_IP,SERVER_PORT))
        
cliente.sendto(b"FIN", (SERVER_IP,SERVER_PORT))
print("Audio enviado correctamente.")
cliente.close()    
        