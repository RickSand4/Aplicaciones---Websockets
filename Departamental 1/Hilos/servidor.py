import socket
import threading
import json
from concurrent.futures import ThreadPoolExecutor

HOST = '0.0.0.0'
PORT = 6003
MAX_CLIENTES = 5

clientes = []
lock = threading.Lock()
semaforo = threading.Semaphore(MAX_CLIENTES)

def manejar_clientes(conn,addr):
    print(f"Cliente conectado: {addr}")
    with conn:
        while True:
            datos = conn.recv(1024)
            if not datos: 
                break
                
            mensaje = json.loads(datos.decode())
                
            with lock: #Seccion Crítico
                for cliente in clientes:
                    if cliente != conn:
                        cliente.sendall(json.dumps(mensaje).encode())
    with lock:
        clientes.remove(conn)
    semaforo.release()
    print(f"Cliente desconectado: {addr}")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST,PORT))
servidor.listen()
print("Servidor de mensajería iniciado...")

with ThreadPoolExecutor(max_workers=MAX_CLIENTES) as executor:
    while True:
        conn, addr = servidor.accept()
        semaforo.acquire()
        with lock:
            clientes.append(conn)
        executor.submit(manejar_clientes, conn, addr)
