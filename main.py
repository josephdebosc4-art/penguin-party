import sys
import os

# ==============================================================================
# CONFIGURATION AUTOMATIQUE DES CHEMINS ET IMPORTS (NE PAS TOUCHER)
# ==============================================================================
# Récupère le dossier racine (penguin-party)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Ajoute le dossier 'src' aux dossiers de recherche de Python pour les sous-fichiers
SRC_PATH = os.path.join(BASE_DIR, "src")
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

# Chemins d'accès pour les images et les sons
IMAGES_DIR = os.path.join(BASE_DIR, "assets", "images")
SONS_DIR = os.path.join(BASE_DIR, "assets", "sons")
# ==============================================================================

import pygame
import hashlib
import subprocess

# Vos imports d'origine fonctionnent maintenant directement !
from base import Joueur
from PlayervsPlayer import lancer_jeu
from PlayervsIA import lancer_jeu_vsIA

# Initialisation de Pygame
pygame.init()
pygame.mixer.init()

# Configuration de la fenêtre
fenetre = pygame.display.set_mode((800, 600))

# Chargement sécurisé de vos images depuis 'assets/images/'
background = pygame.image.load(os.path.join(IMAGES_DIR, "penguin.png"))
background_1 = pygame.image.load(os.path.join(IMAGES_DIR, "page_1.png"))
background1 = pygame.transform.scale(background_1, (800, 600))
background_2 = pygame.image.load(os.path.join(IMAGES_DIR, "page_2.png"))
background2 = pygame.transform.scale(background_2, (800, 600))
background_3 = pygame.image.load(os.path.join(IMAGES_DIR, "page_3.png"))
background3 = pygame.transform.scale(background_3, (800, 600))
background_4 = pygame.image.load(os.path.join(IMAGES_DIR, "page_4.png"))
background4 = pygame.transform.scale(background_4, (800, 600))

# Charger et redimensionner les images des flèches
fleche_gauche = pygame.image.load(os.path.join(IMAGES_DIR, "fleche-gauche.png"))
fleche_gauche = pygame.transform.scale(fleche_gauche, (50, 50))

# [Conservez le reste de votre code d'origine exactement à l'identique en dessous]

# Le reste de votre code (fleche_droite, boutons, fonctions, etc.) se place ici sans changement...
fleche_droite = pygame.image.load(os.path.join(IMAGES_DIR, "fleche-droite.png"))
fleche_droite = pygame.transform.scale(fleche_droite, (50, 50))  # Redimensionner à 50x50 pixels

pygame.display.set_caption("Formulaire d'inscription")

# Charger les ressources
background = pygame.image.load(os.path.join(IMAGES_DIR, "penguin.png"))
icon_parametres = pygame.image.load(os.path.join(IMAGES_DIR, "engrenage.png"))
icon_parametres = pygame.transform.scale(icon_parametres, (40, 40))
pygame.mixer.music.load(os.path.join(SONS_DIR, "ice_cave.mp3"))
pygame.mixer.music.set_volume(0.05)
pygame.mixer.music.play(-1)  # Jouer en boucle
button_sound = pygame.mixer.Sound(os.path.join(SONS_DIR, "korok.mp3"))
button_sound2 = pygame.mixer.Sound(os.path.join(SONS_DIR, "ooT.mp3"))

# Police
font = pygame.font.Font(None, 50)

def dessiner_bouton(fenetre, rect, texte, couleur, border_radius=20, ombre=True):
    shadow_offset = 6
    shadow_color = (180, 180, 180)
    font_bouton = pygame.font.Font(None, 50)
    if ombre:
        shadow_rect = rect.move(shadow_offset, shadow_offset)
        pygame.draw.rect(fenetre, shadow_color, shadow_rect, border_radius=border_radius)
    pygame.draw.rect(fenetre, couleur, rect, border_radius=border_radius)
    texte_surface = font_bouton.render(texte, True, (255, 255, 255))
    texte_rect = texte_surface.get_rect(center=rect.center)
    fenetre.blit(texte_surface, texte_rect)

# Variables globales
sound_on = True  # Le son est activé par défaut


# Fonction pour dessiner l'interface principale
def dessiner_interface_principale(joueur_actuel, nb_joueurs):
    fenetre.fill((255, 255, 255))
    fenetre.blit(background, (0, 0))

    # Titre centré
    titre = font.render("Création de compte :", True, (0, 0, 0))
    titre_rect = titre.get_rect(center=(400, 80))
    fenetre.blit(titre, titre_rect)

    # Indication du joueur actuel
    indication = font.render(f"Joueur {joueur_actuel} sur {nb_joueurs}", True, (0, 0, 0))
    indication_rect = indication.get_rect(center=(400, 140))
    fenetre.blit(indication, indication_rect)

    # Question centrée
    question = font.render("Connexion, création ou invité ?", True, (0, 0, 0))
    question_rect = question.get_rect(center=(400, 180))
    fenetre.blit(question, question_rect)

    # Boutons arrondis, ombre portée, couleurs modernes
    global button_rect, button_rect2, button_rect_invite
    button_rect = pygame.Rect(420, 260, 220, 90)  # "Connexion" à droite
    button_rect2 = pygame.Rect(90, 260, 220, 90)  # "Créer compte" à gauche
    button_rect_invite = pygame.Rect(260, 380, 280, 90)  # "Invité" au centre

    # Ombre portée
    shadow_offset = 8
    shadow_color = (180, 180, 180)
    pygame.draw.rect(fenetre, shadow_color, button_rect.move(shadow_offset, shadow_offset), border_radius=30)
    pygame.draw.rect(fenetre, shadow_color, button_rect2.move(shadow_offset, shadow_offset), border_radius=30)
    pygame.draw.rect(fenetre, shadow_color, button_rect_invite.move(shadow_offset, shadow_offset), border_radius=30)

    # Bouton "Créer compte"
    pygame.draw.rect(fenetre, (60, 180, 90), button_rect2, border_radius=30)
    text3 = font.render("Créer compte", True, (255, 255, 255))
    text_rect3 = text3.get_rect(center=button_rect2.center)
    fenetre.blit(text3, text_rect3)

    # Bouton "Connexion"
    pygame.draw.rect(fenetre, (0, 120, 255), button_rect, border_radius=30)
    text4 = font.render("Connexion", True, (255, 255, 255))
    text_rect4 = text4.get_rect(center=button_rect.center)
    fenetre.blit(text4, text_rect4)

    # Bouton "Invité"
    pygame.draw.rect(fenetre, (255, 165, 0), button_rect_invite, border_radius=30)
    text5 = font.render("Invité", True, (255, 255, 255))
    text_rect5 = text5.get_rect(center=button_rect_invite.center)
    fenetre.blit(text5, text_rect5)


# Fonction pour dessiner le bouton "Paramètres"


def interface_stats_joueur():
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Statistiques du joueur")

    # Saisie du pseudo
    input_box = pygame.Rect(250, 200, 300, 50)
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color = color_inactive
    active = False
    pseudo = ""
    error_message = ""
    stats = None

    clock = pygame.time.Clock()
    running = True
    while running:
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Titre
        titre = font.render("Statistiques du joueur", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 80))
        fenetre.blit(titre, titre_rect)

        # Champ de saisie du pseudo
        pygame.draw.rect(fenetre, color, input_box, 3, border_radius=12)
        txt_surface = font.render(pseudo, True, (0, 0, 0))
        fenetre.blit(txt_surface, (input_box.x + 10, input_box.y + 10))
        instruction = font.render("Entrez le pseudo :", True, (0, 0, 0))
        fenetre.blit(instruction, (input_box.x, input_box.y - 40))

        # Bouton Valider
        bouton_valider = pygame.Rect(300, 300, 200, 50)
        dessiner_bouton(fenetre, bouton_valider, "Valider", (0, 120, 255))

        # Bouton Retour en haut à gauche
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(fenetre, bouton_retour, "Retour", (200, 0, 0))

        # Affichage des stats si trouvées
        if stats:
            txt_vic = font.render(f"Victoires : {stats['victoires']}", True, (0, 120, 0))
            txt_def = font.render(f"Défaites : {stats['defaites']}", True, (200, 0, 0))
            fenetre.blit(txt_vic, (300, 400))
            fenetre.blit(txt_def, (300, 460))

        # Message d'erreur
        if error_message:
            error_surface = font.render(error_message, True, (255, 0, 0))
            error_rect = error_surface.get_rect(center=(400, 370))
            fenetre.blit(error_surface, error_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    running = False  # Quitter l'interface stats
                if input_box.collidepoint(event.pos):
                    active = True
                    color = color_active
                else:
                    active = False
                    color = color_inactive
                if bouton_valider.collidepoint(event.pos):
                    if pseudo.strip() == "":
                        error_message = "Veuillez entrer un pseudo."
                        stats = None
                    else:
                        joueur = Joueur(pseudo.strip(), "")
                        try:
                            stats = joueur.get_stats()  # Retourne {'victoires': x, 'defaites': y}
                            error_message = ""
                        except Exception:
                            error_message = "Joueur introuvable."
                            stats = None
            if event.type == pygame.KEYDOWN and active:
                if event.key == pygame.K_RETURN:
                    pass
                elif event.key == pygame.K_BACKSPACE:
                    pseudo = pseudo[:-1]
                else:
                    pseudo += event.unicode

        pygame.display.flip()
        clock.tick(30)



def dessiner_bouton_parametres(fenetre):
    global button_rect3
    button_rect3 = pygame.Rect(5, 5, 50, 50)  # Bouton "Paramètres"
    pygame.draw.rect(fenetre, (206, 206, 206), button_rect3)
    fenetre.blit(icon_parametres, (button_rect3.x + 5, button_rect3.y + 5))
    return button_rect3  # Retourner le rectangle


# Fonction pour dessiner le bouton "Son"
def dessiner_bouton_son(fenetre):
    global sound_on
    bouton_son = pygame.Rect(10, 550, 150, 40)  # Position en bas à gauche
    pygame.draw.rect(fenetre, (100, 100, 100), bouton_son)
    texte_son = font.render("Son : ON" if sound_on else "Son : OFF", True, (255, 255, 255))
    texte_son_rect = texte_son.get_rect(center=bouton_son.center)
    fenetre.blit(texte_son, texte_son_rect)
    return bouton_son

def afficher_message_accueil(message, joueurs):

    # Configuration de la fenêtre
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Message d'accueil !")

    # Couleurs
    BLANC = (255, 255, 255)
    NOIR = (0, 0, 0)

    # Police et texte
    font = pygame.font.Font(None, 80)
    texte_surface = font.render(message, True, NOIR)

    # Position initiale du texte (hors de l'écran à droite)
    x = 800
    y = 300

    bouton_jouer = pygame.Rect(300, 350, 200, 50)

    # Boucle principale
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_jouer.collidepoint(event.pos):
                    print("✅ Bouton 'Jouer' cliqué")
                    button_sound.play()
                    lancer_jeu(nb_joueurs, joueurs)
                    return  # On quitte l'écran d'accueil

        # Nettoyer l'écran
        fenetre.fill(BLANC)

        # Dessiner le texte défilant
        fenetre.blit(texte_surface, (x, y))
        x -= 4
        if x < -texte_surface.get_width():
            x = 800

        # Dessiner le bouton "Jouer"
        pygame.draw.rect(fenetre, (0, 0, 255), bouton_jouer)
        texte_jouer = font.render("Jouer", True, (255, 255, 255))
        texte_jouer_rect = texte_jouer.get_rect(center=bouton_jouer.center)
        fenetre.blit(texte_jouer, texte_jouer_rect)

        # Rafraîchir l'affichage
        pygame.display.flip()
        clock.tick(60)

    

    # Configuration de la fenêtre
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Interface Jouer")

    # Charger l'image de fond
    background = pygame.image.load("penguin.png")
    background = pygame.transform.scale(background, (800, 600))

    # Boucle principale
    while True:
        # Nettoyer l'écran et dessiner l'image de fond
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Ajouter un titre
        titre = font.render("Interface Jouer", True, (0, 0, 0))
        fenetre.blit(titre, (300, 50))

        # Ajouter un bouton "Retour"
        bouton_retour = pygame.Rect(10, 10, 100, 50)
        pygame.draw.rect(fenetre, (200, 0, 0), bouton_retour)
        texte_retour = font.render("Retour", True, (255, 255, 255))
        texte_retour_rect = texte_retour.get_rect(center=bouton_retour.center)
        fenetre.blit(texte_retour, texte_retour_rect)

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):  # Bouton "Retour"
                    button_sound.play()
                    return  # Retour à l'interface principale

        # Mettre à jour l'affichage
        pygame.display.flip()

def interface_oui(joueur, dernier_joueur):
    fenetre2 = pygame.display.set_mode((800, 600))
    input_box = pygame.Rect(250, 220, 300, 50)
    input_box2 = pygame.Rect(250, 320, 300, 50)
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color1 = color_inactive
    color2 = color_inactive

    clock = pygame.time.Clock()
    active1 = False
    active2 = False
    text1 = ""
    text2 = ""
    real_text2 = ""
    error_message = ""

    while True:
        fenetre2.fill((255, 255, 255))
        fenetre2.blit(background, (0, 0))

        # Titre centré
        titre = font.render(f"Création du compte - Joueur {joueur}", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 100))
        fenetre2.blit(titre, titre_rect)

        # Instruction pseudo centrée au-dessus du champ
        instruction_email = font.render("Entrez votre pseudo :", True, (0, 0, 0))
        instruction_email_rect = instruction_email.get_rect(center=(400, input_box.y - 25))
        fenetre2.blit(instruction_email, instruction_email_rect)

        # Champ pseudo
        input_border_radius = 12
        input_shadow_offset = 4

        # Ombre (gris clair)
        shadow_rect1 = input_box.copy()
        shadow_rect1.x += input_shadow_offset
        shadow_rect1.y += input_shadow_offset
        pygame.draw.rect(fenetre2, (200, 200, 200), shadow_rect1, border_radius=input_border_radius)

        # Fond blanc
        pygame.draw.rect(fenetre2, (255, 255, 255), input_box, border_radius=input_border_radius)

        # Bordure colorée
        pygame.draw.rect(fenetre2, color1, input_box, 3, border_radius=input_border_radius)

        # Texte pseudo
        max_width = input_box.width - 20
        display_text1 = text1
        while font.size(display_text1)[0] > max_width and len(display_text1) > 0:
            display_text1 = display_text1[1:]
        txt_surface1 = font.render(display_text1, True, (0, 0, 0))
        fenetre2.blit(txt_surface1, (input_box.x + 10, input_box.y + 10))

        # Instruction mot de passe centrée au-dessus du champ
        instruction_password = font.render("Entrez votre mot de passe :", True, (0, 0, 0))
        instruction_password_rect = instruction_password.get_rect(center=(400, input_box2.y - 25))
        fenetre2.blit(instruction_password, instruction_password_rect)

        # Champ mot de passe
        shadow_rect2 = input_box2.copy()
        shadow_rect2.x += input_shadow_offset
        shadow_rect2.y += input_shadow_offset
        pygame.draw.rect(fenetre2, (200, 200, 200), shadow_rect2, border_radius=input_border_radius)

        pygame.draw.rect(fenetre2, (255, 255, 255), input_box2, border_radius=input_border_radius)
        pygame.draw.rect(fenetre2, color2, input_box2, 3, border_radius=input_border_radius)

        max_width2 = input_box2.width - 20
        display_text2 = text2
        while font.size(display_text2)[0] > max_width2 and len(display_text2) > 0:
            display_text2 = display_text2[1:]
        txt_surface2 = font.render(display_text2, True, (0, 0, 0))
        fenetre2.blit(txt_surface2, (input_box2.x + 10, input_box2.y + 10))

        # Bouton "Suivant" ou "Jouer" centré
        bouton_suivant = pygame.Rect(220, 400, 360, 50)
        dessiner_bouton(
            fenetre2, bouton_suivant,
            "Jouer" if dernier_joueur else "Suivant",
            (0, 120, 255)
        )

        # Message d'erreur centré et stylé (juste en dessous du bouton)
        if error_message:
            error_bg_rect = pygame.Rect(220, 460, 360, 40)  # y=460, juste sous le bouton
            pygame.draw.rect(fenetre2, (220, 60, 60), error_bg_rect, border_radius=10)
            error_surface = font.render(error_message, True, (255, 255, 255))
            error_rect = error_surface.get_rect(center=error_bg_rect.center)
            fenetre2.blit(error_surface, error_rect)

        # Bouton "Retour" plus grand et texte centré
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(
            fenetre2, bouton_retour,
            "Retour",
            (200, 0, 0)
        )

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()  # Jouer le son
                    return ""  # Retour à l'interface principale
                if input_box.collidepoint(event.pos):
                    active1 = True
                    active2 = False
                    color1 = color_active
                    color2 = color_inactive
                elif input_box2.collidepoint(event.pos):
                    active2 = True
                    active1 = False
                    color2 = color_active
                    color1 = color_inactive
                else:
                    active1 = False
                    active2 = False
                    color1 = color_inactive
                    color2 = color_inactive

                if bouton_suivant.collidepoint(event.pos):
                    button_sound2.play()  # Jouer le son
                    if text1 == "":
                        error_message = "Aucun pseudo n'a été saisi"
                    elif real_text2 == "":
                        error_message = "Aucun mot de passe n'a été saisi"
                    else:
                        from base import Joueur
                        joueur_temp = Joueur(text1, real_text2)
                        if joueur_temp.verifier_compte(text1, real_text2):
                            print(f"✅ Connexion réussie pour l'utilisateur : {text1}")
                            error_message = ""  # Réinitialiser le message d'erreur
                            return text1  # Retourner le pseudo du joueur après connexion réussie
                        else:
                            error_message = "❌ Pseudo ou mot de passe incorrect"

            if event.type == pygame.KEYDOWN:
                if active1:  # Si le champ pseudo est actif
                    if event.key == pygame.K_RETURN:
                        print("Texte entré (1er champ) :", text1)
                        text1 = ""
                    elif event.key == pygame.K_BACKSPACE:
                        text1 = text1[:-1]
                    else:
                        text1 += event.unicode

                if active2:  # Si le champ mot de passe est actif
                    if event.key == pygame.K_RETURN:
                        print("Texte entré (2ème champ) :", real_text2)
                        text2 = ""
                        real_text2 = ""
                    elif event.key == pygame.K_BACKSPACE:
                        real_text2 = real_text2[:-1]
                        text2 = text2[:-1]
                    else:
                        real_text2 += event.unicode
                        text2 += "*"  # Ajoute un astérisque pour chaque caractère

        pygame.display.flip()
        clock.tick(30)

def interface_jouer():
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Penguin Party - Menu Principal")

    # Charger l'image de fond
    background = pygame.image.load(os.path.join(IMAGES_DIR, "penguin.png"))
    background = pygame.transform.scale(background, (800, 600))

    running = True
    while running:
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Titre stylisé
        font_titre = pygame.font.Font(None, 90)
        titre = font_titre.render("PENGUIN PARTY", True, (0, 102, 204))
        ombre = font_titre.render("PENGUIN PARTY", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 90))
        fenetre.blit(ombre, (titre_rect.x + 3, titre_rect.y + 3))  # Ombre légère
        fenetre.blit(titre, titre_rect)

        # Boutons
        bouton_jouer = pygame.Rect(250, 200, 300, 70)
        bouton_parametres = pygame.Rect(250, 290, 300, 70)
        bouton_stats = pygame.Rect(250, 380, 300, 70)
        bouton_quitter = pygame.Rect(250, 470, 300, 70)

        dessiner_bouton(fenetre, bouton_jouer, "Jouer", (0, 120, 255))
        dessiner_bouton(fenetre, bouton_parametres, "Paramètres", (60, 180, 90))
        dessiner_bouton(fenetre, bouton_stats, "Statistiques", (120, 60, 220))
        dessiner_bouton(fenetre, bouton_quitter, "Quitter", (200, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_jouer.collidepoint(event.pos):
                    button_sound.play()
                    interface2_jouer()
                if bouton_parametres.collidepoint(event.pos):
                    button_sound.play()
                    interface_parametres()
                if bouton_stats.collidepoint(event.pos):
                    button_sound.play()
                    interface_stats_joueur()
                if bouton_quitter.collidepoint(event.pos):
                    button_sound.play()
                    pygame.quit()
                    exit()

        pygame.display.flip()
# Interface pour créer un compte (Non)

def interface2_jouer():
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Choix du mode de jeu")

    font_titre = pygame.font.Font(None, 70)
    font_btn = pygame.font.Font(None, 50)
    running = True

    while running:
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Titre
        titre = font_titre.render("Choisissez votre mode de jeu", True, (0, 102, 204))
        titre_rect = titre.get_rect(center=(400, 120))
        fenetre.blit(titre, titre_rect)

        # Boutons
        bouton_humain = pygame.Rect(180, 250, 440, 80)
        bouton_ia = pygame.Rect(180, 350, 440, 80)
        bouton_invite = pygame.Rect(180, 450, 440, 80)
        dessiner_bouton(fenetre, bouton_humain, "Contre des humains", (0, 120, 255))
        dessiner_bouton(fenetre, bouton_ia, "Contre des ordinateurs", (60, 180, 90))
        dessiner_bouton(fenetre, bouton_invite, "Jouer invité", (255, 165, 0))

        # BOUTON RETOUR
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(fenetre, bouton_retour, "Retour", (200, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    return  # Retour au menu principal

                if bouton_humain.collidepoint(event.pos):
                    button_sound.play()
                    nb_joueurs = demander_nombre_joueurs()
                    if nb_joueurs is None:
                        # Si retour dans demander_nombre_joueurs, on reste sur cette interface
                        continue
                    joueurs = creer_comptes_joueurs(nb_joueurs)
                    message = "Bienvenue, " + " et ".join(joueurs) + " !"
                    afficher_message_accueil(message, joueurs)
                    
                    running = False

                if bouton_ia.collidepoint(event.pos):
                    button_sound.play()
                    pseudo = None
                    choix_compte = True
                    while choix_compte:
                        dessiner_interface_principale(1, 1)
                        dessiner_bouton_son(fenetre)
                        dessiner_bouton_parametres(fenetre)
                        pygame.display.flip()

                        for event2 in pygame.event.get():
                            if event2.type == pygame.QUIT:
                                pygame.quit()
                                exit()
                            if event2.type == pygame.MOUSEBUTTONDOWN:
                                if button_rect2.collidepoint(event2.pos):
                                    button_sound.play()
                                    pseudo = interface_non(1, True)
                                    choix_compte = False
                                elif button_rect.collidepoint(event2.pos):
                                    button_sound.play()
                                    pseudo = interface_oui(1, True)
                                    choix_compte = False
                                elif button_rect_invite.collidepoint(event2.pos):
                                    button_sound.play()
                                    pseudo = interface_invite(1, True)
                                    choix_compte = False
                                elif button_rect3.collidepoint(event2.pos):
                                    button_sound.play()
                                    interface_parametres()

                    if pseudo:
                        nb_ia = demander_nombre_joueurs_ia()
                        if nb_ia is None:
                            continue
                        lancer_jeu_vsIA(pseudo, nb_ia)
                        running = False
                if bouton_invite.collidepoint(event.pos):
                    button_sound.play()
                    nb_joueurs = demander_nombre_joueurs()
                    if nb_joueurs is None:
                        continue
                    joueurs = creer_comptes_joueurs_invites(nb_joueurs)
                    if joueurs is None:
                        continue
                    message = "Bienvenue, " + " et ".join(joueurs) + " !"
                    afficher_message_accueil(message, joueurs)
                    running = False
        pygame.display.flip()

def interface_non(joueur, dernier_joueur):
    fenetre2 = pygame.display.set_mode((800, 600))
    input_box = pygame.Rect(250, 220, 300, 50)
    input_box2 = pygame.Rect(250, 320, 300, 50)
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color1 = color_inactive
    color2 = color_inactive

    clock = pygame.time.Clock()
    active1 = False
    active2 = False
    text1 = ""
    text2 = ""
    real_text2 = ""
    error_message = ""

    while True:
        fenetre2.fill((255, 255, 255))
        fenetre2.blit(background, (0, 0))

        # Titre centré
        titre = font.render(f"Création du compte - Joueur {joueur}", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 100))
        fenetre2.blit(titre, titre_rect)

        # Instruction pseudo centrée au-dessus du champ
        instruction_email = font.render("Entrez votre pseudo :", True, (0, 0, 0))
        instruction_email_rect = instruction_email.get_rect(center=(400, input_box.y - 25))
        fenetre2.blit(instruction_email, instruction_email_rect)

        # Champ pseudo
        input_border_radius = 12
        input_shadow_offset = 4

        # Ombre (gris clair)
        shadow_rect1 = input_box.copy()
        shadow_rect1.x += input_shadow_offset
        shadow_rect1.y += input_shadow_offset
        pygame.draw.rect(fenetre2, (200, 200, 200), shadow_rect1, border_radius=input_border_radius)

        # Fond blanc
        pygame.draw.rect(fenetre2, (255, 255, 255), input_box, border_radius=input_border_radius)

        # Bordure colorée
        pygame.draw.rect(fenetre2, color1, input_box, 3, border_radius=input_border_radius)

        # Texte pseudo
        max_width = input_box.width - 20
        display_text1 = text1
        while font.size(display_text1)[0] > max_width and len(display_text1) > 0:
            display_text1 = display_text1[1:]
        txt_surface1 = font.render(display_text1, True, (0, 0, 0))
        fenetre2.blit(txt_surface1, (input_box.x + 10, input_box.y + 10))

        # Instruction mot de passe centrée au-dessus du champ
        instruction_password = font.render("Entrez votre mot de passe :", True, (0, 0, 0))
        instruction_password_rect = instruction_password.get_rect(center=(400, input_box2.y - 25))
        fenetre2.blit(instruction_password, instruction_password_rect)

        # Champ mot de passe
        shadow_rect2 = input_box2.copy()
        shadow_rect2.x += input_shadow_offset
        shadow_rect2.y += input_shadow_offset
        pygame.draw.rect(fenetre2, (200, 200, 200), shadow_rect2, border_radius=input_border_radius)

        pygame.draw.rect(fenetre2, (255, 255, 255), input_box2, border_radius=input_border_radius)
        pygame.draw.rect(fenetre2, color2, input_box2, 3, border_radius=input_border_radius)

        max_width2 = input_box2.width - 20
        display_text2 = text2
        while font.size(display_text2)[0] > max_width2 and len(display_text2) > 0:
            display_text2 = display_text2[1:]
        txt_surface2 = font.render(display_text2, True, (0, 0, 0))
        fenetre2.blit(txt_surface2, (input_box2.x + 10, input_box2.y + 10))

        # Bouton "Suivant" ou "Jouer" centré
        bouton_suivant = pygame.Rect(220, 400, 360, 50)
        dessiner_bouton(
            fenetre2, bouton_suivant,
            "Jouer" if dernier_joueur else "Suivant",
            (0, 120, 255)
        )

        # Message d'erreur centré et stylé (juste en dessous du bouton)
        if error_message:
            error_bg_rect = pygame.Rect(220, 460, 360, 40)  # y=460, juste sous le bouton
            pygame.draw.rect(fenetre2, (220, 60, 60), error_bg_rect, border_radius=10)
            error_surface = font.render(error_message, True, (255, 255, 255))
            error_rect = error_surface.get_rect(center=error_bg_rect.center)
            fenetre2.blit(error_surface, error_rect)

        # Bouton "Retour" plus grand et texte centré
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(
            fenetre2, bouton_retour,
            "Retour",
            (200, 0, 0)
        )

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()  # Jouer le son
                    return ""  # Retour à l'interface principale
                if input_box.collidepoint(event.pos):
                    active1 = True
                    active2 = False
                    color1 = color_active
                    color2 = color_inactive
                elif input_box2.collidepoint(event.pos):
                    active2 = True
                    active1 = False
                    color2 = color_active
                    color1 = color_inactive
                else:
                    active1 = False
                    active2 = False
                    color1 = color_inactive
                    color2 = color_inactive

                if bouton_suivant.collidepoint(event.pos):
                    button_sound2.play()  # Jouer le son
                    if text1 == "":
                        error_message = "Aucun pseudo n'a été saisi"
                    elif real_text2 == "":
                        error_message = "Aucun mot de passe n'a été saisi"
                    else:
                        from base import Joueur
                        joueur_temp = Joueur(text1, real_text2)
                        if joueur_temp.creer_compte():
                            print(f"✅ Compte créé pour l'utilisateur : {text1}")
                            error_message = ""  # Réinitialiser le message d'erreur
                            return text1  # Retourner le pseudo du joueur après création réussie
                        else:
                            error_message = "❌ Ce pseudo existe déjà"

            if event.type == pygame.KEYDOWN:
                if active1:  # Si le champ pseudo est actif
                    if event.key == pygame.K_RETURN:
                        print("Texte entré (1er champ) :", text1)
                        text1 = ""
                    elif event.key == pygame.K_BACKSPACE:
                        text1 = text1[:-1]
                    else:
                        text1 += event.unicode

                if active2:  # Si le champ mot de passe est actif
                    if event.key == pygame.K_RETURN:
                        print("Texte entré (2ème champ) :", real_text2)
                        text2 = ""
                        real_text2 = ""
                    elif event.key == pygame.K_BACKSPACE:
                        real_text2 = real_text2[:-1]
                        text2 = text2[:-1]
                    else:
                        real_text2 += event.unicode
                        text2 += "*"  # Ajoute un astérisque pour chaque caractère

        pygame.display.flip()
        clock.tick(30)

def demander_nombre_joueurs():
    """Demande le nombre de joueurs et retourne ce nombre."""
    global nb_joueurs
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Nombre de joueurs")

    input_box = pygame.Rect(300, 250, 200, 50)
    input_border_radius = 12
    input_shadow_offset = 4
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color = color_inactive
    active = False
    text = ""
    error_message = ""

    clock = pygame.time.Clock()
    while True:
        bouton_valider = pygame.Rect(300, 330, 200, 50)
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_valider.collidepoint(event.pos):
                    try:
                        nb_joueurs = int(text)
                        if 2 <= nb_joueurs <= 6:
                            return nb_joueurs
                        else:
                            error_message = "❌ Le nombre doit être entre 2 et 6."
                    except ValueError:
                        error_message = "❌ Veuillez entrer un nombre valide."
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    return None  # Retour à l'interface précédente
                if input_box.collidepoint(event.pos):
                    active = True
                    color = color_active
                else:
                    active = False
                    color = color_inactive
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:
                        try:
                            nb_joueurs = int(text)
                            if 2 <= nb_joueurs <= 6:
                                return nb_joueurs
                        except ValueError:
                            error_message = "❌ Veuillez entrer un nombre valide."
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        if len(text) < 2:
                            text += event.unicode
                if event.key == pygame.K_TAB:
                    active = not active
                    color = color_active if active else color_inactive

        # Nettoyer l'écran
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Titre centré
        titre = font.render("Choisissez le nombre de joueurs", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 120))
        fenetre.blit(titre, titre_rect)

        # Instruction centrée
        instruction = font.render("Entrez un nombre entre 2 et 6 :", True, (0, 0, 0))
        instruction_rect = instruction.get_rect(center=(400, 200))
        fenetre.blit(instruction, instruction_rect)

        # Ombre (gris clair)
        shadow_rect = input_box.copy()
        shadow_rect.x += input_shadow_offset
        shadow_rect.y += input_shadow_offset
        pygame.draw.rect(fenetre, (200, 200, 200), shadow_rect, border_radius=input_border_radius)

        # Fond blanc
        pygame.draw.rect(fenetre, (255, 255, 255), input_box, border_radius=input_border_radius)

        # Bordure colorée
        pygame.draw.rect(fenetre, color, input_box, 3, border_radius=input_border_radius)

        # Texte dans l'input
        max_width = input_box.width - 20
        display_text = text
        while font.size(display_text)[0] > max_width and len(display_text) > 0:
            display_text = display_text[1:]
        txt_surface = font.render(display_text, True, (0, 0, 0))
        fenetre.blit(txt_surface, (input_box.x + 10, input_box.y + 10))

        # Bouton Valider centré
        bouton_valider = pygame.Rect(300, 330, 200, 50)
        pygame.draw.rect(fenetre, (0, 120, 255), bouton_valider, border_radius=10)
        text_valider = font.render("Valider", True, (255, 255, 255))
        text_valider_rect = text_valider.get_rect(center=bouton_valider.center)
        fenetre.blit(text_valider, text_valider_rect)

        # Bouton Retour
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(fenetre, bouton_retour, "Retour", (200, 0, 0))

        # Message d'erreur centré
        if error_message:
            error_surface = font.render(error_message, True, (255, 0, 0))
            error_rect = error_surface.get_rect(center=(400, 420))
            fenetre.blit(error_surface, error_rect)

        pygame.display.flip()
        clock.tick(30)


def demander_nombre_joueurs_ia():
    """Demande le nombre d'IA et retourne ce nombre."""
    fenetre = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Nombre d'ordinateurs")

    input_box = pygame.Rect(300, 250, 200, 50)
    input_border_radius = 12
    input_shadow_offset = 4
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color = color_inactive
    active = False
    text = ""
    error_message = ""

    clock = pygame.time.Clock()
    while True:
        bouton_valider = pygame.Rect(300, 330, 200, 50)
        bouton_retour = pygame.Rect(20, 20, 140, 60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_valider.collidepoint(event.pos):
                    try:
                        nb_ia = int(text)
                        if 1 <= nb_ia <= 5:
                            return nb_ia
                        else:
                            error_message = "❌ Le nombre doit être entre 1 et 5."
                    except ValueError:
                        error_message = "❌ Veuillez entrer un nombre valide."
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    return None
                if input_box.collidepoint(event.pos):
                    active = True
                    color = color_active
                else:
                    active = False
                    color = color_inactive
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:
                        try:
                            nb_ia = int(text)
                            if 1 <= nb_ia <= 5:
                                return nb_ia
                        except ValueError:
                            error_message = "❌ Veuillez entrer un nombre valide."
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        if len(text) < 2:
                            text += event.unicode
                if event.key == pygame.K_TAB:
                    active = not active
                    color = color_active if active else color_inactive

        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        titre = font.render("Choisissez le nombre d'ordinateurs", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 120))
        fenetre.blit(titre, titre_rect)

        instruction = font.render("Entrez un nombre entre 1 et 5 :", True, (0, 0, 0))
        instruction_rect = instruction.get_rect(center=(400, 200))
        fenetre.blit(instruction, instruction_rect)

        shadow_rect = input_box.copy()
        shadow_rect.x += input_shadow_offset
        shadow_rect.y += input_shadow_offset
        pygame.draw.rect(fenetre, (200, 200, 200), shadow_rect, border_radius=input_border_radius)

        pygame.draw.rect(fenetre, (255, 255, 255), input_box, border_radius=input_border_radius)
        pygame.draw.rect(fenetre, color, input_box, 3, border_radius=input_border_radius)

        display_text = text
        max_width = input_box.width - 20
        while font.size(display_text)[0] > max_width and len(display_text) > 0:
            display_text = display_text[1:]
        txt_surface = font.render(display_text, True, (0, 0, 0))
        fenetre.blit(txt_surface, (input_box.x + 10, input_box.y + 10))

        pygame.draw.rect(fenetre, (0, 120, 255), bouton_valider, border_radius=10)
        text_valider = font.render("Valider", True, (255, 255, 255))
        text_valider_rect = text_valider.get_rect(center=bouton_valider.center)
        fenetre.blit(text_valider, text_valider_rect)

        dessiner_bouton(fenetre, bouton_retour, "Retour", (200, 0, 0))

        if error_message:
            error_surface = font.render(error_message, True, (255, 0, 0))
            error_rect = error_surface.get_rect(center=(400, 420))
            fenetre.blit(error_surface, error_rect)

        pygame.display.flip()
        clock.tick(30)


def interface_regles():
    pages = [background1, background2, background3, background4]  # Liste des pages
    current_page = 0  # Index de la page actuelle
    running = True

    while running:
        # Nettoyer l'écran et afficher la page actuelle
        fenetre.fill((255, 255, 255))
        fenetre.blit(pages[current_page], (0, 0))

        # Nouveau code : bouton "Retour" en haut à droite
        texte_retour = font.render("Retour", True, (255, 255, 255))
        padding_x, padding_y = 30, 10
        largeur_bouton = texte_retour.get_width() + 2 * padding_x
        hauteur_bouton = texte_retour.get_height() + 2 * padding_y
        x_bouton = fenetre.get_width() - largeur_bouton - 20  # 20 px de marge à droite
        y_bouton = 20  # 20 px de marge en haut
        bouton_retour = pygame.Rect(
            x_bouton,
            y_bouton,
            largeur_bouton,
            hauteur_bouton
        )
        pygame.draw.rect(fenetre, (200, 0, 0), bouton_retour, border_radius=12)
        texte_retour_rect = texte_retour.get_rect(center=bouton_retour.center)
        fenetre.blit(texte_retour, texte_retour_rect)

        # Ajouter une flèche "Page suivante" si ce n'est pas la dernière page
        bouton_suivant = None  # Initialiser la variable
        if current_page < len(pages) - 1:
            bouton_suivant = pygame.Rect(730, 530, 50, 50)  # Position en bas à droite
            fenetre.blit(fleche_droite, (bouton_suivant.x, bouton_suivant.y))  # Afficher l'image

        # Ajouter une flèche "Page précédente" si ce n'est pas la première page
        bouton_precedent = None  # Initialiser la variable
        if current_page > 0:
            bouton_precedent = pygame.Rect(20, 530, 50, 50)  # Position en bas à gauche
            fenetre.blit(fleche_gauche, (bouton_precedent.x, bouton_precedent.y))  # Afficher l'image

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):  # Bouton "Retour"
                    button_sound.play()
                    running = False  # Quitter l'interface des règles
                if bouton_suivant and bouton_suivant.collidepoint(event.pos):  # Flèche "Suivant"
                    button_sound.play()
                    current_page += 1  # Passer à la page suivante
                if bouton_precedent and bouton_precedent.collidepoint(event.pos):  # Flèche "Précédent"
                    button_sound.play()
                    current_page -= 1  # Revenir à la page précédente

        # Mettre à jour l'affichage
        pygame.display.flip()

def interface_parametres():
    running = True
    global sound_on
    while running:
        # Fond général
        fenetre.fill((255, 255, 255))
        fenetre.blit(background, (0, 0))

        # Zone centrale semi-transparente
        overlay = pygame.Surface((500, 400), pygame.SRCALPHA)
        overlay.fill((30, 30, 30, 180))  # gris foncé, alpha 180
        fenetre.blit(overlay, (150, 80))

        # Titre centré, police plus grande
        font_titre = pygame.font.Font(None, 70)
        titre = font_titre.render("Paramètres", True, (255, 255, 255))
        titre_rect = titre.get_rect(center=(400, 130))
        fenetre.blit(titre, titre_rect)

        # Bouton Son (ON/OFF)
        bouton_son = pygame.Rect(250, 200, 300, 60)
        dessiner_bouton(
            fenetre, bouton_son,
            "Son : ON" if sound_on else "Son : OFF",
            (60, 180, 90) if sound_on else (220, 60, 60)
        )

        # Bouton Règles du jeu
        bouton_regles = pygame.Rect(250, 290, 300, 60)
        dessiner_bouton(
            fenetre, bouton_regles,
            "Règles du jeu",
            (0, 120, 255)
        )

        # Bouton Retour
        bouton_retour = pygame.Rect(250, 380, 300, 60)
        dessiner_bouton(
            fenetre, bouton_retour,
            "Retour",
            (200, 0, 0)
        )

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    running = False
                if bouton_regles.collidepoint(event.pos):
                    button_sound.play()
                    interface_regles()
                if bouton_son.collidepoint(event.pos):
                    sound_on = not sound_on
                    button_sound.play()
                    if sound_on:
                        pygame.mixer.music.unpause()
                    else:
                        pygame.mixer.music.pause()

        pygame.display.flip()
                
        




    
def dessiner_bouton_parametres(fenetre):
    global button_rect3
    button_rect3 = pygame.Rect(5, 5, 50, 50)  # Bouton "Paramètres"
    pygame.draw.rect(fenetre, (206, 206, 206), button_rect3)
    fenetre.blit(icon_parametres, (button_rect3.x + 5, button_rect3.y + 5))
    return button_rect3  # Retourner le rectangle

def dessiner_bouton_son(fenetre):
    global sound_on
    bouton_son = pygame.Rect(10, 550, 150, 40)  # Position en bas à gauche
    pygame.draw.rect(fenetre, (100, 100, 100), bouton_son)
    texte_son = font.render("Son : ON" if sound_on else "Son : OFF", True, (255, 255, 255))
    texte_son_rect = texte_son.get_rect(center=bouton_son.center)
    fenetre.blit(texte_son, texte_son_rect)
    return bouton_son

sound_on = True  # Le son est activé par défaut

def interface_invite(joueur, dernier_joueur):
    fenetre2 = pygame.display.set_mode((800, 600))
    input_box = pygame.Rect(250, 260, 300, 50)
    color_inactive = (0, 250, 120)
    color_active = (150, 200, 25)
    color = color_inactive

    clock = pygame.time.Clock()
    active = False
    text = ""
    error_message = ""

    while True:
        fenetre2.fill((255, 255, 255))
        fenetre2.blit(background, (0, 0))

        titre = font.render(f"Joueur invité {joueur}", True, (0, 0, 0))
        titre_rect = titre.get_rect(center=(400, 100))
        fenetre2.blit(titre, titre_rect)

        instruction = font.render("Entrez votre pseudo :", True, (0, 0, 0))
        instruction_rect = instruction.get_rect(center=(400, 200))
        fenetre2.blit(instruction, instruction_rect)

        shadow_rect = input_box.copy()
        shadow_rect.x += 4
        shadow_rect.y += 4
        pygame.draw.rect(fenetre2, (200, 200, 200), shadow_rect, border_radius=12)
        pygame.draw.rect(fenetre2, (255, 255, 255), input_box, border_radius=12)
        pygame.draw.rect(fenetre2, color, input_box, 3, border_radius=12)

        display_text = text
        max_width = input_box.width - 20
        while font.size(display_text)[0] > max_width and len(display_text) > 0:
            display_text = display_text[1:]
        txt_surface = font.render(display_text, True, (0, 0, 0))
        fenetre2.blit(txt_surface, (input_box.x + 10, input_box.y + 10))

        bouton_suivant = pygame.Rect(220, 360, 360, 50)
        dessiner_bouton(
            fenetre2, bouton_suivant,
            "Jouer" if dernier_joueur else "Suivant",
            (0, 120, 255)
        )

        if error_message:
            error_bg_rect = pygame.Rect(220, 420, 360, 40)
            pygame.draw.rect(fenetre2, (220, 60, 60), error_bg_rect, border_radius=10)
            error_surface = font.render(error_message, True, (255, 255, 255))
            error_rect = error_surface.get_rect(center=error_bg_rect.center)
            fenetre2.blit(error_surface, error_rect)

        bouton_retour = pygame.Rect(20, 20, 140, 60)
        dessiner_bouton(fenetre2, bouton_retour, "Retour", (200, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bouton_retour.collidepoint(event.pos):
                    button_sound.play()
                    return ""
                if input_box.collidepoint(event.pos):
                    active = True
                    color = color_active
                else:
                    active = False
                    color = color_inactive

                if bouton_suivant.collidepoint(event.pos):
                    button_sound2.play()
                    if text.strip() == "":
                        error_message = "Aucun pseudo n'a été saisi"
                    else:
                        return text.strip()

            if event.type == pygame.KEYDOWN and active:
                if event.key == pygame.K_BACKSPACE:
                    text = text[:-1]
                else:
                    text += event.unicode

        pygame.display.flip()
        clock.tick(30)


def creer_comptes_joueurs_invites(nb_joueurs):
    joueurs = []
    for joueur in range(1, nb_joueurs + 1):
        dernier_joueur = (joueur == nb_joueurs)
        pseudo = interface_invite(joueur, dernier_joueur)
        if not pseudo:
            return None
        joueurs.append(pseudo)
    return joueurs


def creer_comptes_joueurs(nb_joueurs):
    """Affiche l'interface de création/connexion pour chaque joueur et retourne la liste des pseudos."""
    joueurs = []
    for joueur in range(1, nb_joueurs + 1):
        print(f"Configuration pour le joueur {joueur}")
        dernier_joueur = (joueur == nb_joueurs)  # Vérifier si c'est le dernier joueur

        continuer = True
        while continuer:
            dessiner_interface_principale(joueur, nb_joueurs)
            bouton_son = dessiner_bouton_son(fenetre)
            button_rect3 = dessiner_bouton_parametres(fenetre)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_rect2.collidepoint(event.pos):  # Bouton "Créer compte"
                        button_sound.play()
                        pseudo = interface_non(joueur, dernier_joueur)
                        if pseudo: # N'ajoute que si pseudo non vide
                            joueurs.append(pseudo)
                            continuer = False
                        break

                    if button_rect.collidepoint(event.pos):  # Bouton "Connexion"
                        button_sound.play()
                        pseudo = interface_oui(joueur, dernier_joueur)
                        if pseudo: # N'ajoute que si pseudo non vide
                            joueurs.append(pseudo)
                            continuer = False
                        break

                    if button_rect_invite.collidepoint(event.pos):  # Bouton "Invité"
                        button_sound.play()
                        pseudo = interface_invite(joueur, dernier_joueur)
                        if pseudo:
                            joueurs.append(pseudo)
                            continuer = False
                        break

                    if button_rect3.collidepoint(event.pos):  # Bouton "Paramètres"
                        button_sound.play()
                        interface_parametres()

            pygame.display.flip()
    return joueurs

if __name__ == "__main__":
    interface_jouer()







