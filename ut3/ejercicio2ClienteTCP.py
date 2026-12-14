import socket

cliente=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect(("10.108.14.0", 4444))

mensaje = input("Escribe un mensaje: ")

cliente.sendall(mensaje.encode('utf-8'))

respuesta = cliente.recv(1024)

print(f"Respuesta del servidor : {respuesta.decode('utf-8')}")
cliente.close()