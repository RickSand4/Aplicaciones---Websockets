import socket
import struct
import threading
import json
import uuid
from datetime import datetime

# Configuración del grupo multicast
MULTICAST_GROUP = "224.1.1.1"
PORT = 5007
BUFFER_SIZE = 1024

# Identificador único del cliente
CLIENT_ID = str(uuid.uuid4())


def obtener_ip_local():
    """
    Obtiene la IP local del adaptador de red activo.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # No necesita conectarse realmente a Internet;
        # solo fuerza a Windows a seleccionar la interfaz activa.
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()[0]
    except Exception:
        ip_local = "127.0.0.1"
    finally:
        s.close()
    return ip_local


def recibir_mensajes(sock_receptor):
    """
    Escucha mensajes del grupo multicast y los muestra en pantalla.
    Ignora los mensajes enviados por este mismo cliente.
    """
    while True:
        try:
            datos, _ = sock_receptor.recvfrom(BUFFER_SIZE)
            mensaje = json.loads(datos.decode("utf-8"))

            # Ignorar mensajes enviados por este mismo cliente
            if mensaje["id"] == CLIENT_ID:
                continue

            hora = mensaje["hora"]
            usuario = mensaje["usuario"]
            texto = mensaje["texto"]

            print(f"\n[{hora}] {usuario}: {texto}")
            print("Tú: ", end="", flush=True)

        except Exception as e:
            print(f"\nError al recibir mensaje: {e}")
            break


def main():
    nombre_usuario = input("Ingresa tu nombre de usuario: ").strip()
    if not nombre_usuario:
        nombre_usuario = "Usuario"

    interfaz_local = obtener_ip_local()
    print(f"Usando interfaz local: {interfaz_local}")

    # Socket receptor
    sock_receptor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock_receptor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        sock_receptor.bind(("", PORT))
    except Exception as e:
        print(f"Error al enlazar el socket receptor: {e}")
        return

    try:
        # Unirse al grupo multicast usando la IP local real
        mreq = socket.inet_aton(MULTICAST_GROUP) + socket.inet_aton(interfaz_local)
        sock_receptor.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    except Exception as e:
        print(f"Error al unirse al grupo multicast: {e}")
        sock_receptor.close()
        return

    # Socket emisor
    sock_emisor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

    # TTL = 1 para limitar el tráfico a la red local
    ttl = struct.pack('b', 1)
    sock_emisor.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

    # Permite recibir también los mensajes multicast en la misma máquina
    sock_emisor.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_LOOP, 1)

    try:
        # Indica la interfaz de salida multicast
        sock_emisor.setsockopt(
            socket.IPPROTO_IP,
            socket.IP_MULTICAST_IF,
            socket.inet_aton(interfaz_local)
        )
    except Exception as e:
        print(f"Error al configurar la interfaz multicast de salida: {e}")
        sock_receptor.close()
        sock_emisor.close()
        return

    # Hilo para recibir mensajes
    hilo_receptor = threading.Thread(
        target=recibir_mensajes,
        args=(sock_receptor,),
        daemon=True
    )
    hilo_receptor.start()

    print("\nChat multicast iniciado.")
    print("Escribe tus mensajes y presiona Enter para enviarlos.")
    print("Escribe /salir para terminar.\n")

    # Mensaje de entrada
    mensaje_entrada = {
        "id": CLIENT_ID,
        "usuario": nombre_usuario,
        "texto": "se ha unido al chat",
        "hora": datetime.now().strftime("%H:%M:%S")
    }

    sock_emisor.sendto(
        json.dumps(mensaje_entrada).encode("utf-8"),
        (MULTICAST_GROUP, PORT)
    )

    try:
        while True:
            texto = input("Tú: ").strip()

            if texto.lower() == "/salir":
                mensaje_salida = {
                    "id": CLIENT_ID,
                    "usuario": nombre_usuario,
                    "texto": "ha salido del chat",
                    "hora": datetime.now().strftime("%H:%M:%S")
                }

                sock_emisor.sendto(
                    json.dumps(mensaje_salida).encode("utf-8"),
                    (MULTICAST_GROUP, PORT)
                )
                break

            if texto:
                mensaje = {
                    "id": CLIENT_ID,
                    "usuario": nombre_usuario,
                    "texto": texto,
                    "hora": datetime.now().strftime("%H:%M:%S")
                }

                sock_emisor.sendto(
                    json.dumps(mensaje).encode("utf-8"),
                    (MULTICAST_GROUP, PORT)
                )

    except KeyboardInterrupt:
        print("\nChat finalizado por el usuario.")

    finally:
        try:
            # Abandonar el grupo multicast
            mreq = socket.inet_aton(MULTICAST_GROUP) + socket.inet_aton(interfaz_local)
            sock_receptor.setsockopt(socket.IPPROTO_IP, socket.IP_DROP_MEMBERSHIP, mreq)
        except Exception:
            pass

        sock_receptor.close()
        sock_emisor.close()
        print("Conexión cerrada.")


if __name__ == "__main__":
    main()