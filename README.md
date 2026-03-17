# Mini-projet Client/Serveur TCP

## Présentation
Ce projet est un mini-serveur TCP développé en Python, conteneurisé avec Docker.
Le client envoie des commandes textuelles au serveur via une socket TCP.
Le serveur analyse chaque commande et renvoie une réponse appropriée.

## Langage utilisé
Python 3

## Architecture
- **Serveur** : écoute sur le port 5000, reçoit et traite les commandes
- **Client** : se connecte au serveur, envoie des commandes et affiche les réponses
- **Docker** : chaque composant tourne dans un conteneur isolé, reliés par un réseau Docker interne

## Lancement du projet
```bash
docker compose up --build

# Dans un autre terminal :

bash
docker attach mini_client
Commandes disponibles
Commande	Réponse
PING	PONG
ECHO <texte>	<texte>
ADD <a> <b>	résultat
TIME	heure du serveur
HELP	liste des commandes
QUIT	BYE + fermeture

#Difficultés rencontrées
#Le port 5000 était déjà utilisé sur macOS (AirPlay) résolu en mappant sur le port 9000
#Le client démarrait avant le serveur résolu avec un time.sleep(5)