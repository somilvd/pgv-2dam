import socket, threading, os

def atender_cliente(cliente_socket):
    #Recibir comando
    comando=cliente_socket.recv(1024)
    comando=comando.decode('utf-8')
    accion, archivo = comando.rsplit(" ", 1)
    if accion=="GET FILE":
        if os.path.exists(archivo):
            cliente_socket.sendall("OK".encode('utf-8'))
        else:
            cliente_socket.sendall("NO".encode("utf-8"))
        cliente_socket.close()
    elif accion=="PUT FILE":
        file = open(archivo, "wb")
        cliente_socket.sendall("READY".encode('utf-8'))
        while True:
            datos = cliente_socket.recv(1024)
            if not datos:
                file.close()
                cliente_socket.close()
                break
            file.write(datos)
    elif accion=="REMOVE FILE":
        print("Elimina archivo")
    else:
        print("Error")    
    print(f"Acción:{accion} --------------- Archivo:{archivo}")
    print(comando.decode('utf-8'))
    cliente_socket.close()
    return
    
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("0.0.0.0", 4444))
servidor.listen()
while True:
    socket_cliente, addr = servidor.accept()
    t = threading.Thread(target=atender_cliente, args = [socket_cliente, addr])
    t.start()