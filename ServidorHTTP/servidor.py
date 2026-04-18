import socket

HOST = '127.0.0.1'
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Servidor HTTP escuchando en http://{HOST}:{PORT}")

while True:
    client_connection, client_address = server_socket.accept()
    
    request = client_connection.recv(1024).decode()
    print("Solicitud recibida:")
    print(request)
    
    http_response = """HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<html>
<head>
<title>Servidor HTTP</title>
</head>
<body>
<h1>Hola desde el servidor HTTP</h1>
<p>Práctica de redes</p> 
</body>
</html>
"""
    
    client_connection.sendall(http_response.encode())
    client_connection.close()