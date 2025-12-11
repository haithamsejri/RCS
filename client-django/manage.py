#!/usr/bin/env python
"""Utilitaire en ligne de commande de Django pour les tâches administratives."""
import os  # Importation du module os pour interagir avec le système d'exploitation
import sys  # Importation du module sys pour interagir avec l'interpréteur Python


def main():
    """Exécute les tâches administratives."""
    # Définit la variable d'environnement pour les paramètres de Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projet_django.settings')
    try:
        # Tente d'importer la fonction pour exécuter les commandes Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si Django n'est pas installé ou introuvable, lève une erreur explicite
        raise ImportError(
            "Impossible d'importer Django. Êtes-vous sûr qu'il est installé et "
            "disponible dans votre variable d'environnement PYTHONPATH ? Avez-vous "
            "oublié d'activer un environnement virtuel ?"
        ) from exc
    # Exécute la commande passée en argument (ex: runserver, migrate)
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    # Point d'entrée du script
    main()
