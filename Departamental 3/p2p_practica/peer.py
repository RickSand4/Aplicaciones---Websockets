import socket
import threading
import sys
 
BUFFER_SIZE = 1024
ENCODING = "utf-8"
running = True
 
 
def recibir_mensajes(socket_servidor):
    """Escucha conexiones entrantes y muestra los mensajes recibidos."""
    global running
 
    while running:
        try:
            conexion, direccion = socket_servidor.accept()
 
            with conexion:
                datos = conexion.recv(BUFFER_SIZE)
 
                if not datos:
                    continue
 
                mensaje = datos.decode(ENCODING)
 
                if mensaje.strip().lower() == "__salir__":
                    print(f"\n[{direccion[0]}:{direccion[1]}] avisó que cerró su nodo.")
                else:
                    print(f"\nMensaje recibido de {direccion[0]}:{direccion[1]}: {mensaje}")
 
                print("p2p> ", end="", flush=True)
 
        except OSError:
            break
        except Exception as error:
            print(f"\nError al recibir mensaje: {error}")
 
 
def enviar_mensaje(host_destino, puerto_destino, mensaje):
    """Se conecta temporalmente con otro nodo y envía un mensaje."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socket_cliente:
            socket_cliente.connect((host_destino, puerto_destino))
            socket_cliente.sendall(mensaje.encode(ENCODING))
        return True
 
    except ConnectionRefusedError:
        print("No se pudo conectar con el nodo destino.")
        print("Verifica que el otro nodo esté activo y escuchando.")
    except TimeoutError:
        print("Tiempo de espera agotado al intentar conectar.")
    except OSError as error:
        print(f"Error de red: {error}")
 
    return False
 
 
def mostrar_uso():
    print("Uso:")
    print("  python peer.py <puerto_local> <host_destino> <puerto_destino>")
    print()
    print("Ejemplo para ejecutar dos nodos en la misma computadora:")
    print("  Terminal 1: python peer.py 5001 127.0.0.1 5002")
    print("  Terminal 2: python peer.py 5002 127.0.0.1 5001")
 
 
def main():
    global running
 
    if len(sys.argv) != 4:
        mostrar_uso()
        return
 
    try:
        puerto_local = int(sys.argv[1])
        host_destino = sys.argv[2]
        puerto_destino = int(sys.argv[3])
    except ValueError:
        print("Los puertos deben ser números enteros.")
        return
 
    socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
 
    try:
        socket_servidor.bind(("0.0.0.0", puerto_local))
        socket_servidor.listen()
    except OSError as error:
        print(f"No se pudo iniciar el nodo en el puerto {puerto_local}: {error}")
        return
 
    print("Nodo P2P activo")
    print(f"Escuchando en el puerto local: {puerto_local}")
    print(f"Nodo destino configurado: {host_destino}:{puerto_destino}")
    print("Escribe mensajes para enviarlos al nodo destino.")
    print("Escribe 'salir' para cerrar este nodo.")
 
    hilo_receptor = threading.Thread(
        target=recibir_mensajes,
        args=(socket_servidor,),
        daemon=True
    )
    hilo_receptor.start()
 
    try:
        while True:
            mensaje = input("p2p> ")
 
            if mensaje.strip().lower() in ("salir", "exit", "quit"):
                enviar_mensaje(host_destino, puerto_destino, "__salir__")
                break
 
            if mensaje.strip():
                enviar_mensaje(host_destino, puerto_destino, mensaje)
 
    except KeyboardInterrupt:
        print("\nInterrupción manual del usuario.")
 
    finally:
        running = False
        socket_servidor.close()
        print("Nodo P2P finalizado.")
 
 
if __name__ == "__main__":
    main()
