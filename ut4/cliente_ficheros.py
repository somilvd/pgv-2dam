import socket, sys

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = sys.argv[1]
port = int(sys.argv[2])
server = (ip, port)
accion=sys.argv[3]
archivo = sys.argv[4]

cliente.connect(server)
if accion=="GET":
    cliente.sendall(f"GET FILE {archivo}".encode('utf-8'))
    respuesta = cliente.recv(1024)
    respuesta = respuesta.decode('utf-8')
    if respuesta == "OK":
        print("Recibir archivo")
    else:
        print("No existe el archivo")

elif accion=="PUT":
    cliente.sendall(f"PUT FILE {archivo}".encode("utf-8"))
    preparado=cliente.recv(100)
    if preparado.decode('utf-8') == "READY":
        fichero=open(archivo, "rb")
        while True:
            datos=fichero.read(1024)
            if not datos:
                fichero.close()
                break
            cliente.sendall(datos)
elif accion=="REMOVE":
    print("Elimina archivo")
else:
    print("Error de comando")
cliente.close()

fichero = open(archivo, "rb")

while True:
    datos = fichero.read(1024)
    if not datos:
        fichero.close()
        break
    cliente.sendall(datos)
cliente.close()