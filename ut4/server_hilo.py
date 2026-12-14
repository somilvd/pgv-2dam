import socket, threading

def atender_cliente(cliente_socket, direccion_puerto):
    file = open(f"archivo_{direccion_puerto[0]}", "wb")
    while True:
        datos = cliente_socket.recv(1024)
        if not datos:
            break
        file.write(datos)
    file.close()
    
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("0.0.0.0", 4444))
servidor.listen()
while True:
    socket_cliente, addr = servidor.accept()
    t = threading.Thread(target=atender_cliente, args = [socket_cliente, addr])
    t.start()