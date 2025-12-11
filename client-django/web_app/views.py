import requests  # Importation de la bibliothèque requests pour faire des appels HTTP
from django.shortcuts import render  # Importation de la fonction render pour afficher des templates HTML

# L'adresse de notre API Flask (qui doit tourner !)
FLASK_API_URL = "http://127.0.0.1:5000/products"  # URL de base de l'API Flask pour récupérer les produits

def product_list_view(request):
    """
    Vue Django pour afficher la liste des produits.
    Cette vue appelle l'API Flask pour obtenir les données et les passe au template.
    """
    try:
        # On appelle l'API Flask avec une requête GET
        response = requests.get(FLASK_API_URL)
        response.raise_for_status() # Lève une erreur si la requête échoue (code HTTP 4xx ou 5xx)

        # On récupère le contenu de la réponse au format JSON
        produits = response.json()

    except requests.exceptions.RequestException as e:
        # En cas d'erreur (si l'API Flask ne tourne pas ou est inaccessible)
        print(f"Erreur de connexion à l'API Flask: {e}")  # Affichage de l'erreur dans la console
        produits = []  # On définit une liste vide pour éviter de faire planter la page

    # On prépare le contexte (les données) à envoyer au template HTML
    context = {
        'produits': produits  # La liste des produits récupérée
    }
    # On rend le template 'product_list.html' avec les données du contexte
    return render(request, 'product_list.html', context)