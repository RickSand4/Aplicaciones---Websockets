import socket
import selectors
import types
import os
import random

HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 4096

sel = selectors.DefaultSelector()
def aceptar_conexion(sock):
    conn,addr = sock.accept()
    print(f"Conexion aceptada desde {addr}")
    conn.setblocking(False)
    data = types.SimpleNamespace(addr = addr, int = b"",outb = b"", file = None)
    sel.register(conn,selectors.EVENT_READ, data = data)
def atender_cliente(key,mask):
    sock = key.fileobj
    data = key.data
    if mask & selectors.EVENT_READ:
        recv_data = sock.recv(BUFFER_SIZE)
        if recv_data:
            nombre_archivo = recv_data.decode().strip()
            print(f"Cliente solicitda:{nombre_archivo}")
            if os.path.exists(nombre_archivo):
                data.file = open(nombre_archivo,'rb')
                sel.modify(sock,selectors.EVENT_WRITE,data=data)
            else:
                sock.send(b"ERROR: Archivo no encontrado")
                sel.unregister(sock)
                sock.close()
        else:
            sel.unregister(sock)
            sock.close()
        if mask & selectors.EVENT_WRITE:
            bloque = data.file.read(BUFFER_SIZE)
            if bloque:
                sock.send(bloque)
            else:
                print(f"Transferencia completada para {data.addr}")
                data.file.close()
                sel.unregister(sock)
                sock.close()
def iniciar_servidor():
                sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
                sock.bind((HOST,PORT))
                sock.listen()
                print(f"Servidor escuchando en {HOST}:{PORT}")
                sock.setblocking(False)
                sel.register(sock,selectors.EVENT_READ,data = None)
                
                while True:
                    eventos = sel.select(timeout=None)
                    for key,mask in eventos:
                        if key.data is None:
                            aceptar_conexion(key.fileobj)
                        else:
                            atender_cliente(key, mask)
if __name__ == "__main__":
                    iniciar_servidor()