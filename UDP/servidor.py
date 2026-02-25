import socket

HOST = "127.0.0.1"
PORT = 7000
BUFFER_SIZE = 4096

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((HOST, PORT))

print("Servidor UDP listo para recibir audio...")

with open("audio_recibido.wav", "wb") as archivo:
    while True:
        datos, direccion = servidor.recvfrom(BUFFER_SIZE)
        if datos == b"FIN": #Se compara la transomisión del archivo de los datos en binario
            break
        archivo.write(datos)
        
print("Recepción de audio finalizada.")
servidor.close()
#SOCK:_DGRAM indica uso de UDP. rcvfrom() recibe datos y la dirección 
