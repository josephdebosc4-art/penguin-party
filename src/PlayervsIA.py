import pygame
from classe import Input, Button
import time
import random

def lancer_jeu_vsIA(pseudo_joueur, nb_IA):
    pygame.init()

    nb_joueurs = nb_IA + 1
    pseudos = [pseudo_joueur] + [f"IA {i+1}" for i in range(nb_IA)]

    NOIR = (0, 0, 0)
    BLANC = (255, 255, 255)
    BLEU = (0, 0, 255)
    ROUGE = (255, 0, 0)
    VERT = (0, 255, 0)
    JAUNE = (255, 255, 0)
    GRIS = (200, 200, 200)
    VIOLET = (238, 130, 238)

    window = pygame.display.set_mode((1100, 750))


    #LIGNE 1

    line1_button1 = Button(window, 90, 70, 200, 620, "", 0, VERT, BLANC, NOIR)
    line1_button2 = Button(window, 90, 70, 300, 620, "", 0, VERT, BLANC, NOIR)
    line1_button3 = Button(window, 90, 70, 400, 620, "", 0, VERT, BLANC, NOIR)
    line1_button4 = Button(window, 90, 70, 500, 620, "", 0, VERT, BLANC, NOIR)
    line1_button5 = Button(window, 90, 70, 600, 620, "", 0, VERT, BLANC, NOIR)
    line1_button6 = Button(window, 90, 70, 700, 620, "", 0, VERT, BLANC, NOIR)
    line1_button7 = Button(window, 90, 70, 800, 620, "", 0, VERT, BLANC, NOIR)

    #LIGNE 2

    line2_button1 = Button(window, 90, 70, 250, 520, "", 0, VERT, BLANC, NOIR)
    line2_button2 = Button(window, 90, 70, 350, 520, "", 0, VERT, BLANC, NOIR)
    line2_button3 = Button(window, 90, 70, 450, 520, "", 0, VERT, BLANC, NOIR)
    line2_button4 = Button(window, 90, 70, 550, 520, "", 0, VERT, BLANC, NOIR)
    line2_button5 = Button(window, 90, 70, 650, 520, "", 0, VERT, BLANC, NOIR)
    line2_button6 = Button(window, 90, 70, 750, 520, "", 0, VERT, BLANC, NOIR)

    #LIGNE 3

    line3_button1 = Button(window, 90, 70, 300, 420, "", 0, VERT, BLANC, NOIR)
    line3_button2 = Button(window, 90, 70, 400, 420, "", 0, VERT, BLANC, NOIR)
    line3_button3 = Button(window, 90, 70, 500, 420, "", 0, VERT, BLANC, NOIR)
    line3_button4 = Button(window, 90, 70, 600, 420, "", 0, VERT, BLANC, NOIR)
    line3_button5 = Button(window, 90, 70, 700, 420, "", 0, VERT, BLANC, NOIR)

    #LIGNE 4

    line4_button1 = Button(window, 90, 70, 350, 320, "", 0, VERT, BLANC, NOIR)
    line4_button2 = Button(window, 90, 70, 450, 320, "", 0, VERT, BLANC, NOIR)
    line4_button3 = Button(window, 90, 70, 550, 320, "", 0, VERT, BLANC, NOIR)
    line4_button4 = Button(window, 90, 70, 650, 320, "", 0, VERT, BLANC, NOIR)

    #LIGNE 5 

    line5_button1 = Button(window, 90, 70, 400, 220, "", 0, VERT, BLANC, NOIR)
    line5_button2 = Button(window, 90, 70, 500, 220, "", 0, VERT, BLANC, NOIR)
    line5_button3 = Button(window, 90, 70, 600, 220, "", 0, VERT, BLANC, NOIR)

    #LIGNE 6

    line6_button1 = Button(window, 90, 70, 450, 120, "", 0, VERT, BLANC, NOIR)
    line6_button2 = Button(window, 90, 70, 550, 120, "", 0, VERT, BLANC, NOIR)

    #LIGNE 7

    line7_button1 = Button(window, 90, 70, 500, 20, "", 0, VERT, BLANC, NOIR)

    #LISTE DE BOUTONS

    boutons = [
        line1_button1, line1_button2, line1_button3, line1_button4, line1_button5, line1_button6, line1_button7,
        line2_button1, line2_button2, line2_button3, line2_button4, line2_button5, line2_button6,
        line3_button1, line3_button2, line3_button3, line3_button4, line3_button5,
        line4_button1, line4_button2, line4_button3, line4_button4,
        line5_button1, line5_button2, line5_button3,
        line6_button1, line6_button2,
        line7_button1
    ]






    #INPUT CHOIX

    font_input = pygame.font.Font(None, 50)
    input_choix_couleur = Input(800, 100, 250, 50, font_input, NOIR, BLANC, NOIR, 5)
    submit_button = Button(window, 60, 200, 820, 180, "Valider", 50, NOIR, BLANC, NOIR)
    skip_button = Button(window, 60, 200, 820, 380, "Passer", 50, NOIR, BLANC, NOIR)
    end_button = Button(window, 60, 200, 850, 480, "Fin", 50, NOIR, BLANC, NOIR)


    afficher_message_erreur_choix = False
    afficher_message_erreur_couleur = False
    afficher_message_interdit = False
    temps_message_erreur = 0


    liste_liste_couleur = []
    for _ in range(nb_joueurs):
        while True:
            main = [random.randint(1, 3) for _ in range(5)]
            if sum(main) == 9:
                liste_liste_couleur.append(main)
                break

    font_resultat = pygame.font.Font(None, 50)

    # Regroupe les listes de cartes dans une seule liste
    noms_couleurs = ["ROUGE", "VERT", "BLEU", "JAUNE", "VIOLET"]
    couleurs = [ROUGE, VERT, BLEU, JAUNE, VIOLET]
    positions_y = [400, 450, 500, 550, 600]


    menu_principal = True
    running = True
    score = False

    couleur_carte = None

    tour = 1
    tour_position = 100
    while running:

        window.fill((200, 200, 200))

        if afficher_message_interdit:
            if time.time() - temps_message_erreur < 3:  # moins de 5 secondes écoulées
                font = pygame.font.Font(None, 40)
                texte = font.render("Interdit !!", True, ROUGE)
                text_position = texte.get_rect(center=(900, 500))
                window.blit(texte, text_position)
            else:
                afficher_message_erreur_choix = False


        if afficher_message_erreur_choix:
            if time.time() - temps_message_erreur < 3:  # moins de 5 secondes écoulées
                font = pygame.font.Font(None, 40)
                texte = font.render("Couleur indisponible", True, ROUGE)
                text_position = texte.get_rect(center=(900, 280))
                window.blit(texte, text_position)
            else:
                afficher_message_erreur_choix = False 

        if afficher_message_erreur_couleur:
            if time.time() - temps_message_erreur < 3:  # moins de 5 secondes écoulées
                font = pygame.font.Font(None, 30)
                texte = font.render("Mauvaise couleur !!", True, ROUGE)
                text_position = texte.get_rect(center=(950, 580))
                window.blit(texte, text_position)
            else:
                afficher_message_erreur_choix = False 

        if menu_principal:

            

            line1_button1.create()
            line1_button2.create()
            line1_button3.create()
            line1_button4.create()
            line1_button5.create()
            line1_button6.create()
            line1_button7.create()

            line2_button1.create()
            line2_button2.create()
            line2_button3.create()
            line2_button4.create()
            line2_button5.create()
            line2_button6.create()

            line3_button1.create()
            line3_button2.create()
            line3_button3.create()
            line3_button4.create()
            line3_button5.create()

            line4_button1.create()
            line4_button2.create()
            line4_button3.create()
            line4_button4.create()

            line5_button1.create()
            line5_button2.create()
            line5_button3.create()

            line6_button1.create()
            line6_button2.create()

            line7_button1.create()

            if tour == 1:
                input_choix_couleur.draw(window)
                submit_button.create()
                skip_button.create()
            else:
                # Cacher l'input pour les IA
                couleur_carte = None
            end_button.create()

            font_player = pygame.font.Font(None, 30)
            for i in range(nb_joueurs):
                joueur_texte = font_player.render(f"{pseudos[i]} :", True, (0, 0, 0))
                joueur_pos = joueur_texte.get_rect(center=(100, 100 + i * 50))
                window.blit(joueur_texte, joueur_pos)

            def afficher_tour_actuel(window, tour, pos_y):
                font_player = pygame.font.Font(None, 30)
                tour_text = font_player.render("Ton tour", True, ROUGE)
                tour_text_pos = tour_text.get_rect(center=(200, pos_y))
                window.blit(tour_text, tour_text_pos)
            
            afficher_tour_actuel(window, tour, tour_position)

            font_score = pygame.font.Font(None, 50)
            score_card = font_player.render("Carte :", True, NOIR)
            score_card_pos = score_card.get_rect(center=(70, 350))
            window.blit(score_card, score_card_pos)

            red_card = font_player.render("ROUGE :", True, NOIR)
            red_car_pos = score_card.get_rect(center=(70, 400))
            window.blit(red_card, red_car_pos)

            green_card = font_player.render("VERT :", True, NOIR)
            green_card_pos = score_card.get_rect(center=(70, 450))
            window.blit(green_card, green_card_pos)

            blue_card = font_player.render("BLEU :", True, NOIR)
            blue_card_pos = score_card.get_rect(center=(70, 500))
            window.blit(blue_card, blue_card_pos)

            yellow_card = font_player.render("JAUNE :", True, NOIR)
            yellow_card_pos = score_card.get_rect(center=(70, 550))
            window.blit(yellow_card, yellow_card_pos)

            purple_card = font_player.render("VIOLET :", True, NOIR)
            purple_card_pos = score_card.get_rect(center=(70, 600))
            window.blit(purple_card, purple_card_pos)


            joueur_courant = tour - 1

            if score:
                joueur_courant = tour - 1

                # Le joueur humain a joué une carte
                for i, couleur in enumerate(couleurs):
                    if couleur_carte == couleur and liste_liste_couleur[joueur_courant][i] > 0:
                        liste_liste_couleur[joueur_courant][i] -= 1
                        break

                # Vérifie victoire du joueur
                if sum(liste_liste_couleur[joueur_courant]) == 0:
                    print("\n===== Decks restants à la fin normale (victoire) =====")
                    for i, deck in enumerate(liste_liste_couleur):
                        print(f"{pseudos[i]} : {deck} (Total : {sum(deck)})")
                    print("======================================================\n")

                    texte1 = font_resultat.render("Le jeu est fini !", True, NOIR)
                    texte2 = font_resultat.render(f"{pseudos[joueur_courant]} a gagné !", True, NOIR)
                    window.blit(texte1, (750, 250))
                    window.blit(texte2, (750, 300))
                    pygame.display.flip()
                    pygame.time.delay(5000)
                    running = False
                    continue

                # Tour des IA : une seule fois chacune
                for _ in range(nb_IA):
                    tour = (tour % nb_joueurs) + 1
                    tour_position = 100 + 50 * (tour - 1)
                    joueur_ia = tour - 1

                    couleurs_dispo = [i for i, nb in enumerate(liste_liste_couleur[joueur_ia]) if nb > 0]
                    if not couleurs_dispo:
                        continue

                    index_couleur = random.choice(couleurs_dispo)
                    couleur_carte = couleurs[index_couleur]
                    carte_posee = False

                    for i, bouton in enumerate(boutons):
                        if bouton.background_color == BLANC:
                            voisins_bas = []
                            if i in range(7, 13):
                                voisins_bas = [boutons[i - 7], boutons[i - 6]]
                            elif i in range(13, 18):
                                voisins_bas = [boutons[i - 6], boutons[i - 5]]
                            elif i in range(18, 22):
                                voisins_bas = [boutons[i - 5], boutons[i - 4]]
                            elif i in range(22, 25):
                                voisins_bas = [boutons[i - 4], boutons[i - 3]]
                            elif i in range(25, 27):
                                voisins_bas = [boutons[i - 3], boutons[i - 2]]
                            elif i == 27:
                                voisins_bas = [boutons[25], boutons[26]]

                            if voisins_bas:
                                if (voisins_bas[0].background_color != BLANC and
                                    voisins_bas[1].background_color != BLANC and
                                    (voisins_bas[0].background_color == couleur_carte or
                                    voisins_bas[1].background_color == couleur_carte)):
                                    bouton.changer_couleur(couleur_carte)
                                    carte_posee = True
                                    break
                            else:
                                bouton.changer_couleur(couleur_carte)
                                carte_posee = True
                                break

                    if carte_posee:
                        liste_liste_couleur[joueur_ia][index_couleur] -= 1
                        
                        if sum(liste_liste_couleur[joueur_ia]) == 0:
                            print("\n===== Decks restants à la fin normale (victoire) =====")
                            for i, deck in enumerate(liste_liste_couleur):
                                print(f"{pseudos[i]} : {deck} (Total : {sum(deck)})")
                            print("======================================================\n")

                            texte1 = font_resultat.render("Le jeu est fini !", True, NOIR)
                            texte2 = font_resultat.render(f"{pseudos[joueur_ia]} a gagné !", True, NOIR)
                            window.blit(texte1, (750, 250))
                            window.blit(texte2, (750, 300))
                            pygame.display.flip()
                            pygame.time.delay(5000)
                            running = False
                            break

                # Fin des tours IA → retour au joueur
                if running:
                    tour = 1
                    tour_position = 100
                score = False

            # Affichage dynamique des cartes du joueur courant
            for i, nb in enumerate(liste_liste_couleur[joueur_courant]):
                card_number = font_player.render(str(nb), True, NOIR)
                card_pos_number = card_number.get_rect(center=(150, positions_y[i]))
                window.blit(card_number, card_pos_number)
            
        

        for event in pygame.event.get() :
            if event.type == pygame.QUIT:
                pygame.quit()

            input_choix_couleur.handle_event(event)
            
            if menu_principal and skip_button.is_clicked(event):
                # Faire jouer toutes les IA une seule fois chacune
                for _ in range(nb_IA):
                    tour = (tour % nb_joueurs) + 1
                    tour_position = 100 + 50 * (tour - 1)
                    joueur_ia = tour - 1

                    couleurs_disponibles = [i for i, nb in enumerate(liste_liste_couleur[joueur_ia]) if nb > 0]
                    if not couleurs_disponibles:
                        continue

                    index_couleur = random.choice(couleurs_disponibles)
                    couleur_carte = couleurs[index_couleur]
                    carte_posee = False

                    for i, bouton in enumerate(boutons):
                        if bouton.background_color == BLANC:
                            voisins_bas = []
                            if i in range(7, 13):
                                voisins_bas = [boutons[i - 7], boutons[i - 6]]
                            elif i in range(13, 18):
                                voisins_bas = [boutons[i - 6], boutons[i - 5]]
                            elif i in range(18, 22):
                                voisins_bas = [boutons[i - 5], boutons[i - 4]]
                            elif i in range(22, 25):
                                voisins_bas = [boutons[i - 4], boutons[i - 3]]
                            elif i in range(25, 27):
                                voisins_bas = [boutons[i - 3], boutons[i - 2]]
                            elif i == 27:
                                voisins_bas = [boutons[25], boutons[26]]

                            if voisins_bas:
                                if (voisins_bas[0].background_color != BLANC and
                                    voisins_bas[1].background_color != BLANC and
                                    (voisins_bas[0].background_color == couleur_carte or
                                    voisins_bas[1].background_color == couleur_carte)):
                                    bouton.changer_couleur(couleur_carte)
                                    carte_posee = True
                                    break
                            else:
                                bouton.changer_couleur(couleur_carte)
                                carte_posee = True
                                break

                    if carte_posee:
                        liste_liste_couleur[joueur_ia][index_couleur] -= 1

                        if sum(liste_liste_couleur[joueur_ia]) == 0:
                            print("\n===== Decks restants à la fin normale (victoire) =====")
                            for i, deck in enumerate(liste_liste_couleur):
                                print(f"{pseudos[i]} : {deck} (Total : {sum(deck)})")
                            print("======================================================\n")

                            texte1 = font_resultat.render("Le jeu est fini !", True, NOIR)
                            texte2 = font_resultat.render(f"{pseudos[joueur_ia]} a gagné !", True, NOIR)
                            window.blit(texte1, (750, 250))
                            window.blit(texte2, (750, 300))
                            pygame.display.flip()
                            pygame.time.delay(5000)
                            running = False
                            break

                # Une fois toutes les IA jouées, on revient au joueur
                if running:
                    tour = 1
                    tour_position = 100


            if menu_principal and end_button.is_clicked(event):
                ending_liste = [sum(liste) for liste in liste_liste_couleur]
                min_val = min(ending_liste)
                gagnant = ending_liste.index(min_val) + 1


                texte1 = font_resultat.render("Fin anticipée !", True, NOIR)
                texte2 = font_resultat.render(f"{pseudos[gagnant - 1]} a gagné !", True, NOIR)
                window.blit(texte1, (750, 250))
                window.blit(texte2, (750, 300))
                pygame.display.flip()
                pygame.time.delay(5000)
                running = False

            if menu_principal and submit_button.is_clicked(event):
                couleur_carte_text = input_choix_couleur.get_text().lower()  # On passe en minuscule pour éviter les erreurs
                couleur_map = {
                    "rouge": (ROUGE, 0),
                    "vert": (VERT, 1),
                    "bleu": (BLEU, 2),
                    "jaune": (JAUNE, 3),
                    "violet": (VIOLET, 4)
                }

                if couleur_carte_text not in couleur_map:
                    afficher_message_erreur_choix = True
                    afficher_message_erreur_couleur = False  # Ne pas afficher les deux en même temps
                    temps_message_erreur = time.time()
                else:
                    couleur_temp, couleur_index = couleur_map[couleur_carte_text]
                    joueur_courant = tour - 1
                    if liste_liste_couleur[joueur_courant][couleur_index] == 0:
                        afficher_message_erreur_choix = True  # 👉 couleur indisponible
                        afficher_message_erreur_couleur = False
                        temps_message_erreur = time.time()
                        couleur_carte = None  # 🔒 empêche toute pose

                    else:
                        couleur_carte = couleur_temp  # ✅ on autorise la pose
                        afficher_message_erreur_couleur = False
                        afficher_message_erreur_choix = False
            elif menu_principal and line1_button1.is_clicked(event):        
                    if couleur_carte is not None and line1_button1.background_color == BLANC:
                        line1_button1.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button2.is_clicked(event):
                    if couleur_carte is not None and line1_button2.background_color == BLANC:
                        line1_button2.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button3.is_clicked(event):
                    if couleur_carte is not None and line1_button3.background_color == BLANC:
                        line1_button3.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button3.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button4.is_clicked(event):
                    if couleur_carte is not None and line1_button4.background_color == BLANC:
                        line1_button4.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button4.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button5.is_clicked(event):
                    if couleur_carte is not None and line1_button5.background_color == BLANC:
                        line1_button5.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button5.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button6.is_clicked(event):
                    if couleur_carte is not None and line1_button6.background_color == BLANC:
                        line1_button6.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button6.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line1_button7.is_clicked(event):
                    if couleur_carte is not None and line1_button7.background_color == BLANC:
                        line1_button7.changer_couleur(couleur_carte)
                        score = True
                    elif line1_button7.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button1.is_clicked(event):
                    if couleur_carte is not None and line2_button1.background_color == BLANC:
                        if (
                            line1_button1.background_color != BLANC and
                            line1_button2.background_color != BLANC and
                            (couleur_carte == line1_button1.background_color or couleur_carte == line1_button2.background_color)
                        ):
                            line2_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button2.is_clicked(event):
                    if couleur_carte is not None and line2_button2.background_color == BLANC:
                        if (
                            line1_button3.background_color != BLANC and
                            line1_button2.background_color != BLANC and
                            (couleur_carte == line1_button3.background_color or couleur_carte == line1_button2.background_color)
                        ):
                            line2_button2.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button3.is_clicked(event):
                    if couleur_carte is not None and line2_button3.background_color == BLANC:
                        if (
                            line1_button3.background_color != BLANC and
                            line1_button4.background_color != BLANC and
                            (couleur_carte == line1_button3.background_color or couleur_carte == line1_button4.background_color)
                        ):
                            line2_button3.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button3.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button4.is_clicked(event):
                    if couleur_carte is not None and line2_button4.background_color == BLANC:
                        if (
                            line1_button5.background_color != BLANC and
                            line1_button4.background_color != BLANC and
                            (couleur_carte == line1_button5.background_color or couleur_carte == line1_button4.background_color)
                        ):
                            line2_button4.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button4.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button5.is_clicked(event):
                    if couleur_carte is not None and line2_button5.background_color == BLANC:
                        if (
                            line1_button5.background_color != BLANC and
                            line1_button6.background_color != BLANC and
                            (couleur_carte == line1_button5.background_color or couleur_carte == line1_button6.background_color)
                        ):
                            line2_button5.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button5.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line2_button6.is_clicked(event):
                    if couleur_carte is not None and line2_button6.background_color == BLANC:
                        if (
                            line1_button7.background_color != BLANC and
                            line1_button6.background_color != BLANC and
                            (couleur_carte == line1_button7.background_color or couleur_carte == line1_button6.background_color)
                        ):
                            line2_button6.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line2_button6.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line3_button1.is_clicked(event):
                    if couleur_carte is not None and line3_button1.background_color == BLANC:
                        if (
                            line2_button1.background_color != BLANC and
                            line2_button2.background_color != BLANC and
                            (couleur_carte == line2_button1.background_color or couleur_carte == line2_button2.background_color)
                        ):
                            line3_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line3_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line3_button2.is_clicked(event):
                    if couleur_carte is not None and line3_button2.background_color == BLANC:
                        if (
                            line2_button3.background_color != BLANC and
                            line2_button2.background_color != BLANC and
                            (couleur_carte == line2_button3.background_color or couleur_carte == line2_button2.background_color)
                        ):
                            line3_button2.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line3_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line3_button3.is_clicked(event):
                    if couleur_carte is not None and line3_button3.background_color == BLANC:
                        if (
                            line2_button3.background_color != BLANC and
                            line2_button4.background_color != BLANC and
                            (couleur_carte == line2_button3.background_color or couleur_carte == line2_button4.background_color)
                        ):
                            line3_button3.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line3_button3.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line3_button4.is_clicked(event):
                    if couleur_carte is not None and line3_button4.background_color == BLANC:
                        if (
                            line2_button5.background_color != BLANC and
                            line2_button4.background_color != BLANC and
                            (couleur_carte == line2_button5.background_color or couleur_carte == line2_button4.background_color)
                        ):
                            line3_button4.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line3_button4.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line3_button5.is_clicked(event):
                    if couleur_carte is not None and line3_button5.background_color == BLANC:
                        if (
                            line2_button5.background_color != BLANC and
                            line2_button6.background_color != BLANC and
                            (couleur_carte == line2_button5.background_color or couleur_carte == line2_button6.background_color)
                        ):
                            line3_button5.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line3_button5.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line4_button1.is_clicked(event):
                    if couleur_carte is not None and line4_button1.background_color == BLANC:
                        if (
                            line3_button1.background_color != BLANC and
                            line3_button2.background_color != BLANC and
                            (couleur_carte == line3_button1.background_color or couleur_carte == line3_button2.background_color)
                        ):
                            line4_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line4_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line4_button2.is_clicked(event):
                    if couleur_carte is not None and line4_button2.background_color == BLANC:
                        if (
                            line3_button3.background_color != BLANC and
                            line3_button2.background_color != BLANC and
                            (couleur_carte == line3_button3.background_color or couleur_carte == line3_button2.background_color)
                        ):
                            line4_button2.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line4_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line4_button3.is_clicked(event):
                    if couleur_carte is not None and line4_button3.background_color == BLANC:
                        if (
                            line3_button3.background_color != BLANC and
                            line3_button4.background_color != BLANC and
                            (couleur_carte == line3_button3.background_color or couleur_carte == line3_button4.background_color)
                        ):
                            line4_button3.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line4_button3.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line4_button4.is_clicked(event):
                    if couleur_carte is not None and line4_button4.background_color == BLANC:
                        if (
                            line3_button5.background_color != BLANC and
                            line3_button4.background_color != BLANC and
                            (couleur_carte == line3_button5.background_color or couleur_carte == line3_button4.background_color)
                        ):
                            line4_button4.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line4_button4.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line5_button1.is_clicked(event):
                    if couleur_carte is not None and line5_button1.background_color == BLANC:
                        if (
                            line4_button1.background_color != BLANC and
                            line4_button2.background_color != BLANC and
                            (couleur_carte == line4_button1.background_color or couleur_carte == line4_button2.background_color)
                        ):
                            line5_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line5_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line5_button2.is_clicked(event):
                    if couleur_carte is not None and line5_button2.background_color == BLANC:
                        if (
                            line4_button3.background_color != BLANC and
                            line4_button2.background_color != BLANC and
                            (couleur_carte == line4_button3.background_color or couleur_carte == line4_button2.background_color)
                        ):
                            line5_button2.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line5_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line5_button3.is_clicked(event):
                    if couleur_carte is not None and line5_button3.background_color == BLANC:
                        if (
                            line4_button3.background_color != BLANC and
                            line4_button4.background_color != BLANC and
                            (couleur_carte == line4_button3.background_color or couleur_carte == line4_button4.background_color)
                        ):
                            line5_button3.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line5_button3.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line6_button1.is_clicked(event):
                    if couleur_carte is not None and line6_button1.background_color == BLANC:
                        if (
                            line5_button1.background_color != BLANC and
                            line5_button2.background_color != BLANC and
                            (couleur_carte == line5_button1.background_color or couleur_carte == line5_button2.background_color)
                        ):
                            line6_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line6_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line6_button2.is_clicked(event):
                    if couleur_carte is not None and line6_button2.background_color == BLANC:
                        if (
                            line5_button3.background_color != BLANC and
                            line5_button2.background_color != BLANC and
                            (couleur_carte == line5_button3.background_color or couleur_carte == line5_button2.background_color)
                        ):
                            line6_button2.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line6_button2.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            elif menu_principal and line7_button1.is_clicked(event):
                    if couleur_carte is not None and line7_button1.background_color == BLANC:
                        if (
                            line6_button1.background_color != BLANC and
                            line6_button2.background_color != BLANC and
                            (couleur_carte == line6_button1.background_color or couleur_carte == line6_button2.background_color)
                        ):
                            line7_button1.changer_couleur(couleur_carte)
                            score = True
                        else:
                            afficher_message_erreur_couleur = True
                            temps_message_erreur = time.time()
                    elif line7_button1.background_color != BLANC:
                        afficher_message_erreur_couleur = True
                        temps_message_erreur = time.time()
                    else:
                        afficher_message_erreur_choix = True
                        temps_message_erreur = time.time()
            
            case_vide = 0
            for b in boutons:
                if b.background_color == BLANC:
                    case_vide += 1

            if case_vide == 0:
                jeu_fini = False
                gagnant = None

                for i, liste in enumerate(liste_liste_couleur):
                    if sum(liste) == 0:
                        gagnant = i + 1
                        jeu_fini = True
                        break

                font_resultat = pygame.font.Font(None, 50)
                if jeu_fini:
                    texte1 = font_resultat.render("Le jeu est fini !", True, NOIR)
                    texte2 = font_resultat.render(f"{pseudos[gagnant - 1]} a gagné !", True, NOIR)
                else:
                    ending_liste = [sum(liste) for liste in liste_liste_couleur]
                    min_val = min(ending_liste)
                    gagnant = ending_liste.index(min_val) + 1
                    texte1 = font_resultat.render("Le jeu est fini !", True, NOIR)
                    texte2 = font_resultat.render(f"{pseudos[gagnant - 1]} a gagné !", True, NOIR)

                window.blit(texte1, (750, 250))
                window.blit(texte2, (750, 300))
                pygame.display.flip()
                pygame.time.delay(5000)  # Pour que le joueur voie le message
                cartes_posees = sum([1 for b in boutons if b.background_color != BLANC])
                cartes_jouees = sum([10 - sum(deck) for deck in liste_liste_couleur])
                print(f"Cartes posées sur le plateau : {cartes_posees}")
                print(f"Cartes jouées selon les decks : {cartes_jouees}")
                running = False

                

            
        
        
            
        pygame.display.flip()