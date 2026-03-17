# Comparaison des technologies réseau

## Sockets TCP 
Les sockets TCP sont une communication bas niveau. Le protocole est
défini manuellement par le développeur. Dans ce projet le client
envoie une commande texte et le serveur renvoie une réponse. C'est
simple et direct mais tout est à faire soi-même.

## WebSocket
WebSocket permet une connexion persistante entre un client et un
serveur. Il est souvent utilisé pour des applications web en temps
réel comme un chat. Il est plus haut niveau que les sockets TCP.

## REST
REST utilise le protocole HTTP. Le client envoie des requêtes vers
des URLs et le serveur répond. C'est le standard le plus utilisé
pour les APIs web aujourd'hui.

## gRPC
gRPC est un protocole moderne utilisé entre services. Il utilise un
fichier de contrat pour définir les échanges et génère le code
automatiquement. Il est très utilisé dans les architectures
microservices.
