# Port Scanner

Scanner de ports TCP multithread en Python, avec détection d'état
(ouvert / fermé / filtré), récupération de bannières et export JSON.

## Fonctionnalités
- Scan TCP connect parallèle (ThreadPoolExecutor)
- Distinction ouvert / fermé / filtré
- Banner grabbing (identification du service)
- Export des résultats en JSON

## Utilisation
## Utilisation
```bash
python3 scanner.py <cible> [-p <début-fin>] [-o <fichier.json>]
```

| Argument | Description |
|---|---|
| `<cible>` | **Obligatoire.** Adresse IP ou nom d'hôte à scanner (ex : `127.0.0.1`, `scanme.nmap.org`) |
| `-p`, `--ports` | Plage de ports `début-fin` (défaut : `1-1024`) |
| `-o`, `--output` | Fichier JSON où sauvegarder les résultats |

### Exemples
```bash
# Scanner les 1024 premiers ports de sa propre machine
python3 scanner.py 127.0.0.1

# Scanner une plage plus large et exporter en JSON
python3 scanner.py 127.0.0.1 -p 1-9000 -o resultat.json

# Tester un seul port
python3 scanner.py 127.0.0.1 -p 8000-8000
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