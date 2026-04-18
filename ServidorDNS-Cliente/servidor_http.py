# servidor_http.py
import socket

HOST = "127.0.0.1"
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Servidor HTTP en http://{HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    
    request = conn.recv(1024).decode(errors="ignore")
    print("HTTP:", request.split("\n")[0])
    
    response = """HTTP/1.1 200 OK

<html>
<body>
<h1>Servidor Web con DNS propio</h1>
</body>
</html>
"""
    conn.sendall(response.encode())
    conn.close()
