========================================================================
                      PENGUIN PARTY - DOCUMENTATION
========================================================================

Ce projet intègre un système de connexion et de sauvegarde des scores
géré via une base de données relationnelle MySQL (via PyMySQL). 

Pour faire fonctionner le projet localement ou l'héberger, vous devez
configurer votre propre serveur de base de données.

------------------------------------------------------------------------
1. CONFIGURATION REQUISE
------------------------------------------------------------------------
- Un serveur MySQL local (Wampserver, XAMPP, MAMP ou instance MySQL pure).
- Les dépendances Python installées : `pip install pymysql pygame`

------------------------------------------------------------------------
2. STRUCTURE DE LA BASE DE DONNÉES (SQL)
------------------------------------------------------------------------
Créez une base de données nommée `base` et exécutez le script SQL 
suivant pour générer la structure requise (tables Joueur et Partie) :

CREATE DATABASE IF NOT EXISTS `base` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `base`;

-- Table des utilisateurs
CREATE TABLE IF NOT EXISTS `Joueur` (
    `jou_id` INT AUTO_INCREMENT PRIMARY KEY,
    `jou_nom` VARCHAR(50) NOT NULL UNIQUE,
    `jou_mot_de_passe` VARCHAR(64) NOT NULL -- Stockage du hash SHA-256
) ENGINE=InnoDB;

-- Table des historiques de parties
CREATE TABLE IF NOT EXISTS `Partie` (
    `par_id` INT AUTO_INCREMENT PRIMARY KEY,
    `gagnant_id` INT,
    `perdant_id` INT,
    `date_partie` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`gagnant_id`) REFERENCES `Joueur`(`jou_id`) ON DELETE SET NULL,
    FOREIGN KEY (`perdant_id`) REFERENCES `Joueur`(`jou_id`) ON DELETE SET NULL
) ENGINE=InnoDB;

------------------------------------------------------------------------
3. PARAMÈTRES DE CONNEXION DANS LE CODE
------------------------------------------------------------------------
Par défaut, l'application se connecte avec les identifiants standards 
de développement (localhost, root, root).

Si vos identifiants MySQL diffèrent (par exemple, si votre mot de passe 
est vide sous XAMPP), vous devez modifier les blocs de connexion 
suivants dans les scripts Python :

Fichiers à vérifier :
- `src/base.py` (dans le bloc __init__ et dans enregistrer_partie)

Variables à adapter :
    host="localhost",
    user="root",
    password="VOTRE_MOT_DE_PASSE",
    database="base"

------------------------------------------------------------------------
4. SÉCURITÉ DES DONNÉES
------------------------------------------------------------------------
- Mots de passe : L'application ne stocke jamais les mots de passe en 
  clair. Ils sont automatiquement convertis en empreintes numériques 
  (hachage SHA-256) du côté client avant l'insertion dans la table.
- Intégrité : Les contraintes de clés étrangères (`FOREIGN KEY`) 
  assurent le maintien des statistiques même si un compte joueur 
  est supprimé (le système passe les ID à NULL sans bloquer l'historique).

------------------------------------------------------------------------
5. LANCEMENT DU JEU
------------------------------------------------------------------------
Une fois votre serveur MySQL démarré et les tables créées :
Exécutez simplement la commande suivante à la racine du projet :

python main.py
========================================================================