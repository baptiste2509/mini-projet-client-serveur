# Tests réalisés

Tous les tests ont été effectués via `docker attach mini_client`.

## Test 1 — PING
**Commande :** `PING`  
**Réponse obtenue :** `PONG`  
**Résultat :** OK

## Test 2 — ECHO
**Commande :** `ECHO Bonjour`  
**Réponse obtenue :** `Bonjour`  
**Résultat :** OK

## Test 3 — ADD
**Commande :** `ADD 4 7`  
**Réponse obtenue :** `11`  
**Résultat :** OK

## Test 4 — TIME
**Commande :** `TIME`  
**Réponse obtenue :** `13:19:25`  
**Résultat :** OK

## Test 5 — Commande invalide
**Commande :** `XYZ`  
**Réponse obtenue :** `ERROR commande inconnue`  
**Résultat :** OK

## Test 6 — QUIT
**Commande :** `QUIT`  
**Réponse obtenue :** `BYE`  
**Résultat :** OK — fermeture propre de la connexion
