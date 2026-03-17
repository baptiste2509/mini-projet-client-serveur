import socket
import time

HOST = "server"
PORT = 5000

time.sleep(5)  
try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print("Connecté au serveur !")

    while True:
        msg = input("Commande : ")
        client.sendall(msg.encode())
        response = client.recv(1024).decode()
        print("Réponse :", response)
        if msg == "QUIT":
            break

    client.close()

except Exception as e:
    print("Erreur :", e)
