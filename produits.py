from flask import Flask, jsonify  

app = Flask(__name__)

PRODUITS = {
    1: {"id": 1, "nom": "Clavier", "prix": 250},
    2: {"id": 2, "nom": "Souris", "prix": 120},
    3: {"id": 3, "nom": "Ecran", "prix": 1500},
}


@app.route("/produits")
def liste():
    return jsonify(list(PRODUITS.values()))


@app.route("/produits/<int:pid>")
def detail(pid):
    p = PRODUITS.get(pid)
    if p is None:
        return jsonify({"erreur": "Produit introuvable"}), 404
    return jsonify(p)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)