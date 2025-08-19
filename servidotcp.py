import socket
import threading

bind_ip = "0.0.0.0"
bind_port = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((bind_ip, bind_port))
server.listen(5)
print(f"[*] Servidor escuchando en {bind_ip}:{bind_port}")

def handle_client(client_socket, addr):
    print(f"[INFO] Cliente conectado: {addr[0]}:{addr[1]}")
    while True:
        try:
            request = client_socket.recv(1024)
            if not request:
                break
            mensaje = request.decode('utf-8', errors='replace')
            print(f"[CLIENTE {addr[0]}:{addr[1]}] {mensaje}")
            
            # Responder al cliente
            client_socket.send(f"Servidor recibió: {mensaje}".encode('utf-8'))
        except:
            break
    client_socket.close()
    print(f"[INFO] Conexión cerrada con {addr[0]}:{addr[1]}")

while True:
    client, addr = server.accept()
    client_handler = threading.Thread(target=handle_client, args=(client, addr))
    client_handler.start()
