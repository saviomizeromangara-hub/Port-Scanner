# Port Scanner

Scanner de ports TCP multithread en Python, avec détection d'état
(ouvert / fermé / filtré), récupération de bannières et export JSON.

## Fonctionnalités
- Scan TCP connect parallèle (ThreadPoolExecutor)
- Distinction ouvert / fermé / filtré
- Banner grabbing (identification du service)
- Export des résultats en JSON

## Utilisation
```bash
python3 scanner.py 127.0.0.1 -p 1-1024
python3 scanner.py 127.0.0.1 -p 1-9000 -o resultat.json
```

## Exemple de sortie
```
 8000  open  HTTP/1.0 200 OK
```

## Fonctionnement
Pour chaque port, le programme tente une connexion TCP complète
(handshake SYN, SYN-ACK, ACK). Une connexion réussie indique un port
ouvert, un refus (RST) un port fermé, et l'absence de réponse un port
filtré par un pare-feu.

## Limites
- Pas de scan UDP
- Scan TCP connect : détectable dans les logs de la cible

## Avertissement
Ne scanner que des machines dont vous êtes propriétaire ou pour
lesquelles vous avez une autorisation écrite.