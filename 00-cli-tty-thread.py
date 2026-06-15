import socket

HOST = '127.0.0.1'
PORT = 9090

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Recibir bienvenida
print(client.recv(1024).decode())

while True:
    msg = input("> ")
    if not msg: continue
    
    client.send(msg.encode())
    
    if msg.upper() == "EXIT":
        break
        
    respuesta = client.recv(4096).decode()
    print(respuesta)

client.close()