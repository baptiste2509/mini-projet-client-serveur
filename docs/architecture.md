# Architecture du projet

## Schéma logique

+------------------+ TCP +------------------+
| Client | <--------------> | Serveur |
| envoie commande | | analyse commande |
| reçoit réponse | | renvoie réponse |
+------------------+ +------------------+


## Schéma Docker

+------------------------+ réseau Docker +------------------------+
| conteneur client | <-----------------> | conteneur serveur |
| python client.py | | python server.py |
| attend saisie clavier | | écoute sur port 5000 |
+------------------------+ +------------------------+


## Rôle du serveur
Le serveur crée une socket TCP écoute sur le port 5000 et attend
une connexion. Une fois le client connecté, il reçoit les commandes
dans une boucle les traite et renvoie une réponse.

## Rôle du client
Le client crée une socket TCP et se connecte au serveur via le nom
de service Docker `server`. Il envoie les commandes saisies par
l'utilisateur et affiche les réponses reçues.

## Port utilisé
- Port interne Docker : 5000
- Port exposé sur la machine : 9000

## Rôle de Docker
Docker permet d'isoler le serveur et le client dans deux conteneurs
distincts reliés par un réseau interne. Le client joint le serveur
via le nom du service `server` défini dans le compose.yml