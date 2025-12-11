@echo off
title Lancement du Projet Teccart
echo ===================================================
echo    DEMARRAGE DU PROJET DE FIN DE FORMATION
echo    API Flask + React + Django + HTML
echo ===================================================
echo.

:: 1. Lancer l'API Flask (Port 5000) dans une nouvelle fenêtre
echo Lancement du serveur Flask...
start "API SERVER (FLASK)" cmd /k "cd serveur-api && .venv\Scripts\python app.py"

:: 2. Lancer le Client Django (Port 8000) dans une nouvelle fenêtre
echo Lancement du client Django...
start "CLIENT DJANGO" cmd /k "cd client-django && .venv\Scripts\python manage.py runserver"

:: 3. Lancer le Client React (Port 3000) dans une nouvelle fenêtre
echo Lancement du client React...
start "CLIENT REACT" cmd /k "cd client-react && npm start"

:: 4. Ouvrir le Client HTML directement dans le navigateur par défaut
echo Ouverture du client HTML...
timeout /t 3 >nul
start client-html\index.html

echo.
echo ===================================================
echo    TOUT EST LANCE !
echo    Gardez les fenetres ouvertes.
echo ===================================================
pause