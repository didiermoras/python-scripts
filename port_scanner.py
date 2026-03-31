import socket

def escanear_puerto(ip, puerto):
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((ip, puerto))
        print(f"Puerto {puerto} abierto")
        s.close()
    except:
        pass

ip = input("IP a escanear: ")
print(f"Escaneando {ip}...\n")

for puerto in range(1, 1025):
    escanear_puerto(ip, puerto)

print("\nEscaneo completo.")

## Pruébalo primero en ti mismo

#Cuando te pida IP escribe:
#```
#127.0.0.1