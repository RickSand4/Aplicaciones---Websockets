import socket
HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 4096

def solicitar_archivo(nombre_archivo):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.sendall(nombre_archivo.encode())
        with open("Copia_" + nombre_archivo,'wb') as f:
                while True:
                    datos = sock.recv(BUFFER_SIZE)
                    if not datos:
                        break
                    f.write(datos)
                print("Archivo recibido correctamente")
                
if __name__ == "__main__":
    archivo = input("Ingrese el nombre del archivo:")
    solicitar_archivo(archivo)