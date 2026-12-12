from flask import Flask, jsonify, request
import requests

app = Flask(__name__)
URL_PRODUITS = "http://192.168.56.101:5001/produits"
COMMANDES = []


@app.route("/commandes", methods=["POST"])
def creer():
    data = request.get_json()
    pid = data.get("produit_id")
    qte = data.get("quantite", 1)

    try:
        r = requests.get(URL_PRODUITS + "/" + str(pid), timeout=3)
    except requests.exceptions.RequestException:
        return jsonify({"erreur": "Service Produits indisponible"}), 503

    if r.status_code == 404:
        return jsonify({"erreur": "Produit inexistant"}), 404

    produit = r.json()
    cmd = {
        "id": len(COMMANDES) + 1,
        "produit": produit["nom"],
        "quantite": qte,
        "total": produit["prix"] * qte,
    }
    COMMANDES.append(cmd)
    return jsonify(cmd), 201