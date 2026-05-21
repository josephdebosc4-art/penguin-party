import pygame



NOIR = (0, 0, 0)
BLANC = (255, 255, 255)
BLEU = (0, 0, 255)
BLEU_CLAIR = (0, 128, 255)
ROUGE = (255, 0, 0)
VERT = (0, 255, 0)
JAUNE = (255, 255, 0)
GRIS = (200, 200, 200)


class Button:

    def __init__(self, fenetre, hauteur, largeur, x, y, texte, texte_taille, texte_couleur, couleur_fond, couleur_contour):
        self.window = fenetre
        self.height = hauteur
        self.width = largeur
        self.x = x
        self.y = y
        self.text = texte
        self.text_size = texte_taille
        self.text_color = texte_couleur
        self.background_color = couleur_fond
        self.border_color = couleur_contour
    
    def create(self):

        font = pygame.font.Font(None, self.text_size)
        button_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(self.window, self.background_color, button_rect)
        pygame.draw.rect(self.window, self.border_color, button_rect, 3)
        text = font.render(self.text, True, self.text_color)
        text_rect = text.get_rect(center=button_rect.center)
        self.window.blit(text, text_rect)
    
    def is_clicked(self, event):
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            button_rect = pygame.Rect(self.x, self.y, self.width, self.height)
            return button_rect.collidepoint(event.pos)
        return False
    
    def changer_couleur(self, nouvelle_couleur):
        self.background_color = nouvelle_couleur




class Input:
    def __init__(self, x, y, w, h, font, text_color=(0, 0, 0), bg_color=(255, 255, 255), border_color=(0, 0, 0), border_width=2):
        self.rect = pygame.Rect(x, y, w, h)
        self.color = bg_color
        self.border_color = border_color
        self.text_color = text_color
        self.border_width = border_width
        self.font = font
        self.text = ""
        self.active = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Toggle input active state if clicked inside rect
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False

        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                return self.text  # Return text on Enter
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode

    def draw(self, screen):
        # Draw the background
        pygame.draw.rect(screen, self.color, self.rect)
        # Draw the border
        pygame.draw.rect(screen, self.border_color, self.rect, self.border_width)
        # Draw the text
        txt_surface = self.font.render(self.text, True, self.text_color)
        screen.blit(txt_surface, (self.rect.x + 5, self.rect.y + (self.rect.height - txt_surface.get_height()) // 2))

    def get_text(self):
        return self.text

    def clear(self):
        self.text = ""

