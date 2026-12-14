import socket,sys

puerto = int(sys.argv[1])

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

servidor.bind(("0.0.0.0", puerto))

while True:
            datos, addr = servidor.recvfrom(4096)
            mensaje = datos.decode("utf-8")
            cadena = mensaje.split(" ", 1)
            if len(cadena) < 2:
                respuesta = "ERROR"
            else:
                operacion = cadena[0]
                texto = cadena[1]
                if operacion == "UPPER":
                    respuesta = texto.upper()
                elif operacion == "LOWER":
                    respuesta = texto.lower()
                elif operacion == "LEN":
                    respuesta = str(len(texto))
                elif operacion == "REVERSE":
                    respuesta = texto[::-1]
                else:
                    respuesta = "ERROR"
            servidor.sendto(respuesta.encode("utf-8"), addr)
            servidor.close()
