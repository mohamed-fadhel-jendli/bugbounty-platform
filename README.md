Bug Bounty Platform

J'ai développé ce projet web avec Django pour simuler le fonctionnement d'une vraie plateforme de bug bounty. Le but est de permettre à des chercheurs en sécurité de s'inscrire, de consulter les programmes ouverts et de soumettre des rapports de vulnérabilités. De l'autre côté, les administrateurs peuvent trier ces rapports, les valider et attribuer des récompenses financières.

Ce que fait l'application

Pour l'authentification, j'ai mis en place un système complet avec inscription, connexion, déconnexion et un profil utilisateur où le hacker peut voir son historique et ses gains.

Côté gestion des données, on a un catalogue des types de failles, un système de soumission de rapports, et des pages de détails pour tout consulter. D'ailleurs, pour tester le système lors du développement, j'ai créé une soumission d'exemple d'une injection SQL sur un formulaire de login (soumise par un utilisateur "security_ninja"), qui a été marquée comme résolue avec une prime de 1000 euros. Ça permet de voir comment le rendu PDF et le calcul des récompenses fonctionnent en conditions réelles.

Pour aller un peu plus loin, j'ai ajouté quelques fonctionnalités sympas :
- Un tableau de bord avec des statistiques et des graphiques générés dynamiquement avec Matplotlib.
- L'export des rapports de soumission en PDF via ReportLab (très utile pour l'archivage).
- Un design responsive fait avec Bootstrap 5 et des icônes Font Awesome pour que ça ressemble à un vrai produit fini.
- Des pages d'erreur 404 et 500 personnalisées pour une meilleure expérience utilisateur.

La stack technique

Le backend tourne sous Django 6.0.7 avec Python 3.13. Pour le frontend, je suis resté sur du classique mais efficace avec Bootstrap 5.
En développement, la base de données utilise SQLite par défaut, mais le projet est prêt pour PostgreSQL.
J'ai aussi intégré Matplotlib pour la partie data visualisation et ReportLab pour l'export PDF.

Comment lancer le projet chez vous

Il vous faut juste Python 3.10 (ou plus récent) et pip.

1. Clonez le repo et placez-vous dans le dossier du projet.
2. Créez et activez un environnement virtuel (venv).
3. Installez les dépendances principales :
pip install django matplotlib reportlab
4. Préparez la base de données :
python manage.py migrate
5. Créez un compte administrateur pour pouvoir gérer les vulnérabilités depuis l'interface Django :
python manage.py createsuperuser
6. Lancez le serveur local :
python manage.py runserver

Ensuite, ouvrez votre navigateur sur http://127.0.0.1:8000/ et vous pouvez commencer à tester. L'interface d'admin se trouve sur /admin/.

Comment s'en servir

Un utilisateur lambda va s'inscrire, se connecter, puis aller sur la page de soumission. Il remplit le formulaire (titre, description, étapes de reproduction, impact) et choisit le type de vulnérabilité. Une fois soumis, le rapport passe par différents statuts (Nouveau, Trié, En cours de review, Résolu, Rejeté). Si l'admin valide la faille, il peut attribuer un montant en euros et des points de réputation au hacker.

Comment le code est organisé

Le projet est découpé en deux applications Django principales pour garder les choses propres :
- core : C'est le cœur du métier. On y trouve les modèles (Hacker, Vulnerability, Submission), les vues pour les listes et les détails, les formulaires, la logique des statistiques et de l'export PDF, ainsi que tous les templates HTML.
- users : Cette app gère tout ce qui touche à l'authentification (inscription, login, profil).
Le dossier bugbounty contient juste la configuration globale du projet (settings, urls racines).

Auteur

Projet développé par Mohamed Fadhel Jendli. N'hésitez pas à cloner le repo, tester le code et me faire des retours !
