DROP DATABASE IF EXISTS Base;
CREATE DATABASE Base CHARACTER SET 'utf8';
USE Base;

-- Table des joueurs
CREATE TABLE Joueur (
    jou_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    jou_nom VARCHAR(128) NOT NULL,
    jou_mdp VARCHAR(128) NOT NULL,
    PRIMARY KEY (jou_id)
) ENGINE=INNODB;

-- Table des parties jouées
CREATE TABLE Partie (
    partie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    gagnant_id INT UNSIGNED NOT NULL,
    perdant_id INT UNSIGNED NOT NULL,
    date_partie DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (partie_id),
    FOREIGN KEY (gagnant_id) REFERENCES Joueur(jou_id) ON DELETE CASCADE,
    FOREIGN KEY (perdant_id) REFERENCES Joueur(jou_id) ON DELETE CASCADE
) ENGINE=INNODB;


// OR FOR THE DATE BASED ON THE GAME, YOU CAN USE THIS INSTEAD OF THE CURRENT_TIMESTAMP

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


