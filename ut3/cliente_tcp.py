import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect(("10.108.255.0", 4444))

cliente.sendall("GET CODE PLEASE".encode('utf-8'))

codigo, addr=cliente.recvfrom(1024)

print(codigo.decode('utf-8'))

cliente.close()