# Expedition 33 — compagnon Steam (v0.2)

Application web Flask + interface HTML. Le serveur interroge Steam pour les succès du joueur.

## Paramètres
- Jeu : Clair Obscur: Expedition 33
- Steam AppID : `1903340`
- SteamID : `76561198181700818`

## Lancer en local
1. Installer Python 3.10+.
2. Dans ce dossier : `pip install -r requirements.txt`
3. Définir les variables d'environnement :
   - `STEAM_API_KEY` : clé API Steam (secrète, uniquement côté serveur)
   - `STEAM_ID` : `76561198181700818`
4. Lancer : `python app.py`
5. Ouvrir `http://localhost:10000`

Ne jamais publier la clé API dans le dépôt Git, dans `static/index.html`, ni dans une conversation.

## Déploiement Render
1. Créer un dépôt GitHub privé et y envoyer le contenu de cette archive.
2. Dans Render, choisir **New > Web Service**, puis connecter le dépôt.
3. Build Command : `pip install -r requirements.txt`
4. Start Command : `gunicorn app:app`
5. Choisir le plan Free pour un prototype.
6. Dans **Environment**, ajouter :
   - `STEAM_API_KEY` = ta clé API Steam
   - `STEAM_ID` = `76561198181700818`
7. Déployer, puis ouvrir l'URL Render fournie.

Render peut mettre en veille un service gratuit après 15 minutes sans trafic : le premier accès suivant peut prendre environ une minute. Son système de fichiers est éphémère. Cette application conserve les cases manuelles dans le navigateur (localStorage) et ne stocke pas ces données sur le serveur. Exporte régulièrement ta checklist.

## Limites
- Steam fournit les succès et certaines statistiques, pas la liste des objets individuels ramassés dans une sauvegarde.
- L'accès API dépend des paramètres de confidentialité Steam et de la disponibilité des statistiques du jeu.
- Les cases Gestrals/disques de cette version sont un suivi manuel basique ; les localisations détaillées et les autres collectibles doivent être renseignés et vérifiés avant de considérer la base comme exhaustive.
