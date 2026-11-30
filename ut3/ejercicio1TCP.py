import socket

servidor=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind(("0.0.0.0", 5555))
servidor.listen()

cliente, addr = servidor.accept()

print(f"Conexión establecida con el cliente IP: {addr[0]}")

datos = cliente.recv(100)

print(f"Mensaje recibido: {datos.decode('utf-8')}")

mensaje = input("Escribe un mensaje por teclado: ")

cliente.sendall(mensaje.encode('utf-8'))
cliente.close()
servidor.close()