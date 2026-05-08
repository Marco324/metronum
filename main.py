import pygame
import sys
import time
from screens.menu import mostrar_mapa
from screens.select_metodo import mostrar_select_metodo
from managers.level_manager import LevelManager
from managers.save_manager import SaveManager
from core.game_state import GameState

level_manager = LevelManager("data/levels.json")

game_state = GameState()

SaveManager.cargar(game_state)


print(game_state.vidas)


# 1. Configuración Inicial
pygame.init()
WIDTH, HEIGHT = 1200, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Rescate Numérico en Metrorrey")

# Cargar imagen de fondo
background = pygame.image.load("assets/init_background.jpeg")  
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Colores (Paleta inspirada en Metrorrey y FIME)
BLUE_METRO = (54, 175, 250)
DARK_GREY = (30, 30, 30)
WHITE = (255, 255, 255)

# Fuentes
font_title = pygame.font.SysFont("Arial", 50, bold=True)
font_button = pygame.font.SysFont("Arial", 30, bold=True)

def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect(center=(x, y))
    surface.blit(text_obj, text_rect)

def main():
    current_screen = "inicio"
    start_time = None
    clock = pygame.time.Clock()

    while True:
        mouse_pos = pygame.mouse.get_pos()

        # Obtener siempre el nivel actualizado
        nivel = level_manager.get_level(game_state.nivel_actual)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Navegación
            if current_screen == "inicio":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    button_rect = pygame.Rect(0, 0, 200, 60)
                    button_rect.center = (WIDTH // 2, HEIGHT // 2 + 250)
                    if button_rect.collidepoint(mouse_pos):
                        current_screen = "menu"


        # Render
        if current_screen == "inicio":
            screen.blit(background, (0, 0))

            button_rect = pygame.Rect(0, 0, 200, 60)
            button_rect.center = (WIDTH // 2, HEIGHT // 2 + 250)

            button_color = BLUE_METRO
            if button_rect.collidepoint(mouse_pos):
                button_color = (80, 190, 255)
            else:
                button_color = BLUE_METRO  

            pygame.draw.rect(screen, button_color, button_rect, border_radius=12)
            draw_text("INICIAR", font_button, WHITE, screen, WIDTH // 2, HEIGHT // 2 + 250)
        elif current_screen == "menu":
            result = mostrar_mapa(
                screen,
                WIDTH,
                HEIGHT,
                font_title,
                font_button,
                WHITE,
                DARK_GREY,
                event,
                mouse_pos,
                game_state,
                nivel
            )

            if result == "select_metodo":
                current_screen = "select_metodo"
                start_time = time.time()

        elif current_screen == "select_metodo":
            mostrar_select_metodo(
                screen,
                WIDTH,
                HEIGHT,
                font_title,
                font_button,
                WHITE,
                DARK_GREY,
                event,
                mouse_pos,
                game_state,
                nivel,
                start_time
            )

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()