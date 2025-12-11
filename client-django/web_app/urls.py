from django.urls import path  # Importation de la fonction path pour définir les routes
from . import views  # On importe le fichier "views.py" de ce dossier (l'application courante)

# C'est la liste des URLs gérées par CE département (cette application Django)
urlpatterns = [

    # "Pour le chemin vide (''), exécute la fonction 'product_list_view'
    # qui se trouve dans 'views.py'.
    # On donne à cette route le petit nom 'home' pour pouvoir s'y référer ailleurs."
    path('', views.product_list_view, name='home'),
]