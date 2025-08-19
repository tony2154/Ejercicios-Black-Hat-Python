import socket

target_host = "127.0.0.1"
target_port = 9999

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((target_host, target_port))
print(f"[INFO] Conectado a {target_host}:{target_port}")

try:
    while True:
        mensaje = input("Tú: ")
        if mensaje.lower() == "salir":
            break
        client.send(mensaje.encode('utf-8'))

        respuesta = client.recv(4096)
        print(f"Servidor: {respuesta.decode('utf-8')}")
finally:
    client.close()
    print("[INFO] Conexión cerrada")
