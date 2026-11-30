import socket

# IPv4 + TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Interfaz del puerto
servidor.bind(("0.0.0.0", 4444))

# Apertura del puerto
servidor.listen()

# Espera a que se conecte un cliente (BLOQUEANTE)
socket_cliente, addr = servidor.accept()

print(f"IP_Cliente = {addr[0]} Puerto_Cliente = {addr[1]} Protocolo = TCP")

# Recibe mensaje del cliente (BLOQUEANTE)
datos = socket_cliente.recv(1024)

print(f"Cliente: {datos.decode('utf-8')}")

# Envía respuesta al cliente
a = input("Servidor: ")
socket_cliente.sendall(a.encode('utf-8'))

# Cierra la conexión con el cliente
socket_cliente.close()

# Cierra el servidor
servidor.close()