import os  # Importation du module os pour interagir avec le système d'exploitation
from flask import Flask, jsonify, request  # Importation de Flask et des outils pour gérer les requêtes et réponses JSON
from flask_cors import CORS  # Importation de CORS pour permettre les requêtes cross-origin (ex: React vers Flask)
from flask_sqlalchemy import SQLAlchemy  # Importation de SQLAlchemy pour la gestion de la base de données

# Initialisation de l'application Flask
app = Flask(__name__)  # Création de l'instance de l'application Flask
CORS(app)  # Activation de CORS pour autoriser les clients (React, HTML) à communiquer avec cette API

# Configuration de la base de données SQLite
basedir = os.path.abspath(os.path.dirname(__file__))  # Récupération du chemin absolu du dossier courant
# Définition de l'URI de la base de données (fichier products.db dans le dossier courant)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'products.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Désactivation du suivi des modifications pour économiser des ressources

db = SQLAlchemy(app)  # Initialisation de l'objet base de données avec l'application Flask


# --- MODÈLE DE DONNÉES (Structure de la table Produits) ---
class Product(db.Model):
    """
    Classe représentant la table 'product' dans la base de données.
    Chaque instance de cette classe correspond à une ligne dans la table.
    """
    id = db.Column(db.Integer, primary_key=True)  # Colonne ID, clé primaire (unique pour chaque produit)
    name = db.Column(db.String(100), nullable=False)  # Colonne Nom, chaîne de 100 caractères max, obligatoire
    description = db.Column(db.String(200), nullable=False)  # Colonne Description, chaîne de 200 caractères max, obligatoire
    price = db.Column(db.Float, nullable=False)  # Colonne Prix, nombre décimal, obligatoire
    picture = db.Column(db.String(300), nullable=False)  # Colonne Image, URL de l'image, obligatoire

    def to_dict(self):
        """
        Méthode pour convertir l'objet Product en dictionnaire Python.
        Utile pour renvoyer les données au format JSON.
        """
        return {
            "id": self.id,  # L'identifiant du produit
            "name": self.name,  # Le nom du produit
            "description": self.description,  # La description du produit
            "price": self.price,  # Le prix du produit
            "picture": self.picture  # L'URL de l'image du produit
        }


# Création de la base de données et ajout de données initiales
with app.app_context():  # Contexte de l'application nécessaire pour accéder à la base de données
    db.create_all()  # Crée toutes les tables définies (ici la table Product) si elles n'existent pas
    
    # Vérification si la base de données est vide
    if not Product.query.first():  # Si aucun produit n'existe dans la base
        # Création de deux produits par défaut pour l'exemple
        p1 = Product(name="Chaussure Nike", description="Sport noire", price=120.50,
                     picture="https://images.unsplash.com/photo-1542291026-7eec264c27ff")
        p2 = Product(name="Armoire Bois", description="Grande armoire", price=350.00,
                     picture="https://images.unsplash.com/photo-1595428774223-ef52624120d2")
        
        db.session.add(p1)  # Ajout du premier produit à la session
        db.session.add(p2)  # Ajout du deuxième produit à la session
        db.session.commit()  # Validation des changements dans la base de données


# --- ROUTES DE L'API (ENDPOINTS) ---

# 1. GET - Lire tous les produits
@app.route('/products', methods=['GET'])  # Route accessible via /products en méthode GET
def get_products():
    """
    Récupère la liste de tous les produits.
    """
    products = Product.query.all()  # Requête pour obtenir tous les produits de la table
    return jsonify([p.to_dict() for p in products])  # Conversion en liste de dictionnaires et retour en JSON


# 2. GET - Lire un seul produit
@app.route('/products/<int:id>', methods=['GET'])  # Route avec un paramètre dynamique <id>
def get_product(id):
    """
    Récupère un produit spécifique par son ID.
    """
    product = Product.query.get_or_404(id)  # Cherche le produit ou renvoie une erreur 404 si non trouvé
    return jsonify(product.to_dict())  # Retourne le produit au format JSON


# 3. POST - Créer un produit
@app.route('/products', methods=['POST'])  # Route accessible via /products en méthode POST
def add_product():
    """
    Ajoute un nouveau produit à la base de données.
    """
    data = request.get_json()  # Récupération des données JSON envoyées dans la requête
    
    # Création d'une nouvelle instance de Product avec les données reçues
    new_product = Product(
        name=data['name'],
        description=data['description'],
        price=data['price'],
        picture=data['picture']
    )
    
    db.session.add(new_product)  # Ajout du nouveau produit à la session
    db.session.commit()  # Sauvegarde dans la base de données
    
    return jsonify(new_product.to_dict()), 201  # Retourne le produit créé avec le code HTTP 201 (Created)


# 4. PUT - Modifier un produit
@app.route('/products/<int:id>', methods=['PUT'])  # Route pour modifier un produit existant
def update_product(id):
    """
    Met à jour les informations d'un produit existant.
    """
    product = Product.query.get_or_404(id)  # Récupération du produit à modifier
    data = request.get_json()  # Récupération des nouvelles données
    
    # Mise à jour des champs (on garde l'ancienne valeur si la nouvelle n'est pas fournie)
    product.name = data.get('name', product.name)
    product.description = data.get('description', product.description)
    product.price = data.get('price', product.price)
    product.picture = data.get('picture', product.picture)
    
    db.session.commit()  # Sauvegarde des modifications
    return jsonify(product.to_dict())  # Retourne le produit modifié


# 5. DELETE - Supprimer un produit
@app.route('/products/<int:id>', methods=['DELETE'])  # Route pour supprimer un produit
def delete_product(id):
    """
    Supprime un produit de la base de données.
    """
    product = Product.query.get_or_404(id)  # Récupération du produit à supprimer
    db.session.delete(product)  # Marquage du produit pour suppression
    db.session.commit()  # Validation de la suppression
    return jsonify({"message": "Produit supprimé"})  # Confirmation de la suppression


# Point d'entrée du script
if __name__ == '__main__':
    # Lancement de l'application Flask en mode debug sur le port 5000
    app.run(debug=True, port=5000)