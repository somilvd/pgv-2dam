import socket, sys

cliente=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

ip=sys.argv[1]
puerto=int(sys.argv[2])
archivo=sys.argv[3]

fichero=open(archivo,'rb')

while True:
    datos=fichero.read(1024)
    if not datos:
        #Datagrama sin payload => vacio
        print("salimos")
        cliente.sendto(b"",(ip, puerto))
        fichero.close()
        cliente.close()
        break
    cliente.sendto(datos, (ip, puerto))
print("Fin bucle")

import socket


servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


servidor.bind(("0.0.0.0", 4444))

servidor.listen()

while True:
    socket_cliente, addr = servidor.accept() # Esta linea es BLOQUEANTE
    print(f"IP_Cliente = {addr[0]} Puerto_Cliente = {addr[1]} Protocolo = TCP")
    fichero=open(f"archivo_{addr[0]}", "wb")
    while True:
        datos=socket_cliente.recv(1024)
        if not datos:
            break
        #fichero.write(datos)
        print(f"{addr}: {datos.decode('utf-8')}")
        a=input("Respuesta")
        socket_cliente.sendall(a.encode('utf-8'))

    socket_cliente.close()
servidor.close()