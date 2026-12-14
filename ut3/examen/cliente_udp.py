import socket, sys

ip_server=sys.argv[1]
server_port=int(sys.argv[2])
codigo=sys.argv[3]

cliente=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

servidor=(ip_server, server_port)

cliente.connect(servidor)

while True:
    cliente.sendto(f"PRICE {codigo}".encode('utf-8'), servidor)
    datos, addr=cliente.recvfrom(1024)
    if datos.decode('utf-8') == "NO":
        print("NO")
        break
    if datos.decode('utf-8')[:2].startswith("OK"):
        print(datos[3:].decode('utf-8'))
        break
cliente.close()