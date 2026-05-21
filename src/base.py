import pymysql
import hashlib

class Joueur:
    def __init__(self, nom, mot_de_passe):
        self.nom = nom
        self.mot_de_passe = self.hasher_mdp(mot_de_passe)

        try:
            # Connexion à la base de données
            self.conn = pymysql.connect(
                host="localhost",
                user="root",
                password="root",
                database="base"
            )
            self.cursor = self.conn.cursor()
            print("✅ Connexion à la base de données réussie.")
        except pymysql.MySQLError as err:
            print(f"❌ Erreur de connexion à la base de données : {err}")
            self.conn = None
            self.cursor = None

    def hasher_mdp(self, mot_de_passe):
        """Hash le mot de passe avec SHA-256."""
        return hashlib.sha256(mot_de_passe.encode()).hexdigest()

    def verifier_compte(self, nom, mot_de_passe):
        """Vérifie si un compte existe avec le nom et le mot de passe donnés."""
        try:
            # Hacher le mot de passe saisi
            mot_de_passe_hache = hashlib.sha256(mot_de_passe.encode()).hexdigest()

            # Rechercher le mot de passe haché associé au nom d'utilisateur
            self.cursor.execute("SELECT jou_mdp FROM Joueur WHERE jou_nom = %s", (nom,))
            result = self.cursor.fetchone()

            if result:
                # Comparer le mot de passe haché
                mot_de_passe_hache_stocke = result[0]
                return mot_de_passe_hache_stocke == mot_de_passe_hache
            return False
        except Exception as e:
            print(f"Erreur lors de la vérification du compte : {e}")
            return False

    def creer_compte(self):
        """Crée un nouveau compte dans la base."""
        try:
            # Vérifier si le compte existe déjà
            self.cursor.execute("SELECT jou_nom FROM Joueur WHERE jou_nom = %s", (self.nom,))
            result = self.cursor.fetchone()

            if result:
                print(f"❌ Le pseudo '{self.nom}' existe déjà.")
                return False  # Le compte existe déjà

            # Insérer le nouveau compte dans la base
            self.cursor.execute(
                "INSERT INTO Joueur (jou_nom, jou_mdp) VALUES (%s, %s)",
                (self.nom, self.mot_de_passe)
            )
            self.conn.commit()
            print(f"✅ Compte '{self.nom}' créé avec succès.")
            return True
        except pymysql.MySQLError as err:
            print(f"❌ Erreur lors de la création du compte : {err}")
            return False

    def fermer_connexion(self):
        """Ferme la connexion à la base de données."""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
    
    def get_stats(self):
        """Retourne le nombre de victoires et de défaites du joueur depuis la base MySQL."""
        try:
            # Récupérer l'id du joueur
            self.cursor.execute("SELECT jou_id FROM Joueur WHERE jou_nom = %s", (self.nom,))
            result = self.cursor.fetchone()
            if not result:
                raise Exception("Joueur introuvable")
            joueur_id = result[0]
    
            # Compter les victoires
            self.cursor.execute("SELECT COUNT(*) FROM Partie WHERE gagnant_id = %s", (joueur_id,))
            victoires = self.cursor.fetchone()[0]
    
            # Compter les défaites
            self.cursor.execute("SELECT COUNT(*) FROM Partie WHERE perdant_id = %s", (joueur_id,))
            defaites = self.cursor.fetchone()[0]
    
            return {'victoires': victoires, 'defaites': defaites}
        except Exception as e:
            print(f"Erreur lors de la récupération des stats : {e}")
            raise Exception("Joueur introuvable")
        
    def enregistrer_partie(nom_gagnant, nom_perdant):
        try:
            conn = pymysql.connect(
                host="localhost",
                user="root",
                password="root",
                database="base"
            )
            cursor = conn.cursor()

            # Récupérer les ID à partir des noms
            cursor.execute("SELECT jou_id FROM Joueur WHERE jou_nom = %s", (nom_gagnant,))
            gagnant_id = cursor.fetchone()
            cursor.execute("SELECT jou_id FROM Joueur WHERE jou_nom = %s", (nom_perdant,))
            perdant_id = cursor.fetchone()

            if gagnant_id and perdant_id:
                cursor.execute(
                    "INSERT INTO Partie (gagnant_id, perdant_id) VALUES (%s, %s)",
                    (gagnant_id[0], perdant_id[0])
                )
                conn.commit()

            cursor.close()
            conn.close()

        except Exception as e:
            print(f"Erreur lors de l'enregistrement de la partie : {e}")