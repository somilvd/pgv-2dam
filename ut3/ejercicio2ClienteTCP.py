import socket

cliente=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect(("127.0.0.0", 5555))

mensaje = input("Escribe un mensaje: ")

cliente.sendall(mensaje.encode('utf-8'))

respuesta = cliente.recv(1024)

print(respuesta.decode('utf-8'))
cliente.close()