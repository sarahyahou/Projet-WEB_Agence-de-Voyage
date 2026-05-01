# Evasion

Projet web de réservation et de consultation de voyages réalisé en PHP, HTML, CSS, JavaScript et SQL.

## Description
Evasion est une application web permettant à un utilisateur de :
- consulter l’accueil et les destinations,
- rechercher un voyage,
- créer un compte et se connecter,
- gérer son profil,
- réserver un voyage,
- consulter ses réservations,
- supprimer une réservation,
- utiliser une recommandation de voyage basée sur une IA.

## Fonctionnalités principales
- Page d’accueil.
- Inscription et connexion.
- Gestion du profil utilisateur.
- Consultation et réservation de voyages.
- Panier / liste des réservations.
- Recherche et recommandation de voyages par IA.

## Structure du projet

Evasion/
├── index.php # Page d'accueil
├── login.php # Connexion
├── register.php # Inscription
├── profil.php # profil utilisateur
├── voyages.php # page de voyage
├── recherche_ia.php # recommandation IA
├── logout.php # Déconnexion
├── main.js # JavaScript
├── style.css # Styles
├── uploads/ # Photos de profil
├── evasion.sql # Base de données
├── rapport/ # rapport du projet et ses figures
└── README.md

## Rapport
Le dossier `rapport/` contient le rapport du projet en LaTeX :
- `main.tex`
- `rapprot_php.tex`
- `Figures/` : images et schémas utilisés dans le rapport

## Lancer le projet en local
1. Installer un serveur local comme XAMPP, WAMP ou MAMP.
2. Copier le dossier `Evasion` dans le dossier serveur.
3. Importer le fichier `evasion.sql` dans MySQL.
4. Vérifier la configuration de connexion à la base de données dans les fichiers PHP.
5. Ouvrir `index.php` dans le navigateur.

## Remarques
Le projet contient aussi le dossier `rapport/` pour le compte rendu du travail et les visuels associés.