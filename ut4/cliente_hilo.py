import socket, sys

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = sys.argv[1]
port = int(sys.argv[2])
server = (ip, port)
file = sys.argv[3]
cliente.connect(server)

fichero = open(file, "rb")

while True:
    datos = fichero.read(1024)
    if not datos:
        fichero.close()
        break
    cliente.sendall(datos)
cliente.close()