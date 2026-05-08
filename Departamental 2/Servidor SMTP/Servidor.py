import socket

HOST = '127.0.0.1'
PORT = 1025

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Servidor SMTP activo en puerto", PORT)

while True:
    conn, addr = server.accept()
    print("Conexión desde:", addr)

    conn.send(b"220 Servidor SMTP Simple\r\n")

    buffer = ""
    mail_data = ""
    data_mode = False

    while True:
        data = conn.recv(1024).decode()

        if not data:
            break

        buffer += data

        while "\r\n" in buffer:
            line, buffer = buffer.split("\r\n", 1)

            print("Cliente:", line)

            if data_mode:
                if line == ".":
                    with open("correo.txt", "a") as f:
                        f.write(mail_data + "\n---\n")
                    
                    mail_data = ""
                    data_mode = False
                    conn.send(b"250 Mensaje recibido\r\n")
                else:
                    mail_data += line + "\n"

            elif line.startswith("HELO") or line.startswith("EHLO"):
                conn.send(b"250 Hola\r\n")

            elif line.startswith("MAIL FROM"):
                conn.send(b"250 OK\r\n")

            elif line.startswith("RCPT TO"):
                conn.send(b"250 OK\r\n")

            elif line == "DATA":
                data_mode = True
                conn.send(b"354 End data with <CR><LF>.<CR><LF>\r\n")

            elif line == "QUIT":
                conn.send(b"221 Bye\r\n")
                conn.close()
                break

            else:
                conn.send(b"500 Comando no reconocido\r\n")
