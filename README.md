# Microservices Flask sur deux VM VirtualBox

Une mini-boutique découpée en deux microservices REST, chacun hébergé
sur sa propre machine virtuelle. Le service Commandes interroge le service
Produits en HTTP/JSON pour valider un produit et récupérer son prix.

## Architecture

```
Navigateur / curl
      |                 |
      v                 v
+---------------+   +---------------+
| VM2 Commandes |-->| VM1 Produits  |
| 192.168.56.102|   | 192.168.56.101|
| Flask :5002   |   | Flask :5001   |
+---------------+   +---------------+
  Réseau privé hôte VirtualBox 192.168.56.0/24
```

| VM | Service | IP | Port |
|---|---|---|---|
| VM1 | Produits | 192.168.56.101 | 5001 |
| VM2 | Commandes | 192.168.56.102 | 5002 |

![Les deux VM et leurs adresses IP](deux-vm.png)

## Stack

VirtualBox · Ubuntu Server 22.04 · Python 3 · Flask · requests

## Installation (sur chaque VM)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Chaque VM a deux cartes réseau : NAT (accès Internet) et réseau privé
hôte (communication entre VM). Les IP sont fixées avec Netplan.

## Lancement

- VM1 : `python produits.py`
- VM2 : `python commandes.py`

## API
![Liste des produits dans le navigateur](liste-produits.png)

### Service Produits (port 5001)

| Méthode | Route | Réponse |
|---|---|---|
| GET | `/produits` | Liste des produits |
| GET | `/produits/<id>` | Un produit, ou 404 |

### Service Commandes (port 5002)

| Méthode | Route | Réponse |
|---|---|---|
| POST | `/commandes` | Crée une commande (201), 404 si produit inconnu, 503 si Produits injoignable |
| GET | `/commandes` | Liste des commandes |

## Exemple

```bash
curl -X POST http://localhost:5002/commandes \
  -H "Content-Type: application/json" \
  -d '{"produit_id": 2, "quantite": 3}'
```

```json
{"id":1,"produit":"Souris","quantite":3,"total":360}
```
![Commande réussie avec un total de 360](commande-reussie.png)

## Gestion de panne

Si le service Produits est arrêté, le service Commandes détecte
l'échec (timeout de 3 s) et répond `503 Service Produits indisponible`
au lieu de planter.

![Erreur 503 quand le service Produits est arrêté](panne-503.png)

## Pistes d'amélioration

- Conteneuriser avec Docker et Docker Compose
- API Gateway (Nginx) comme point d'entrée unique
- Une base de données par service
- Authentification JWT et HTTPS
- Démarrage automatique avec systemd
