import pygame
import sys

from managers.save_manager import SaveManager

# Definición de colores de las líneas del metro
L1_YELLOW = (255, 193, 7)
L2_GREEN = (40, 167, 69)
L3_ORANGE = (253, 126, 20)

#Color verde
GREEN =(68, 168, 108)
BLACK = (0, 0 ,0)

WIDTH, HEIGHT = 1200, 1000

# Tus datos originales
METRO_DATA = {
    "Linea 1": {
        "color": L1_YELLOW,
        "estaciones": [
            (100, 150), (130, 190), (160, 230), (190, 270), (220, 310), 
            (250, 350), (280, 390), (310, 430), (340, 470), (380, 490), 
            (420, 490), (470, 490), (520, 490), (570, 490), (620, 490), 
            (670, 490), (720, 490), (770, 490)                          
        ]
    },
    "Linea 2": {
        "color": L2_GREEN,
        "estaciones": [
            (420, 100), (420, 140), (420, 180), (420, 220), (420, 260), 
            (420, 300), (420, 340), (420, 380), (420, 420),             
            (420, 490), (420, 540), (450, 580), (490, 600)              
        ]
    },
    "Linea 3": {
        "color": L3_ORANGE,
        "estaciones": [
            (650, 250), (610, 290), (580, 320), (550, 350), (530, 380), 
            (510, 410), (500, 450), (500, 490), (500, 530), (490, 600)  
        ]
    }
}

def centrar_coordenadas(metro_data, width, height):
    """
    Calcula dinámicamente el centro de todo el mapa de estaciones
    y desplaza las coordenadas para que queden en el medio de la ventana.
    """
    # 1. Extraer todas las coordenadas X e Y para encontrar los límites
    todas_las_x = [x for linea in metro_data.values() for x, y in linea["estaciones"]]
    todas_las_y = [y for linea in metro_data.values() for x, y in linea["estaciones"]]
    
    min_x, max_x = min(todas_las_x), max(todas_las_x)
    min_y, max_y = min(todas_las_y), max(todas_las_y)
    
    # 2. Calcular el ancho y alto total de nuestro dibujo del mapa
    mapa_w = max_x - min_x
    mapa_h = max_y - min_y
    
    # 3. Calcular la diferencia (offset) para centrar
    offset_x = (width - mapa_w) // 2 - min_x
    offset_y = (height - mapa_h) // 2 - min_y
    
    # 4. Generar el nuevo diccionario con las coordenadas desplazadas
    metro_data_centrado = {}
    for linea_nombre, linea_info in metro_data.items():
        nuevas_estaciones = [(x + offset_x, y + offset_y) for x, y in linea_info["estaciones"]]
        metro_data_centrado[linea_nombre] = {
            "color": linea_info["color"],
            "estaciones": nuevas_estaciones
        }
    return metro_data_centrado

# Ejecutamos la función UNA SOLA VEZ para optimizar el rendimiento
METRO_DATA_CENTRADO = centrar_coordenadas(METRO_DATA, WIDTH, HEIGHT)


def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect(center=(x, y))
    surface.blit(text_obj, text_rect)

def mostrar_mapa(screen, WIDTH, HEIGHT, font_title, font_button, WHITE, DARK_GREY, event, mouse_pos, game_state, nivel):
    screen.fill(DARK_GREY)

    try:
        background = pygame.image.load("assets/menu_background4.png")  
        background = pygame.transform.scale(background, (WIDTH, HEIGHT))
        screen.blit(background, (0, 0))

        # Título del juego
        draw_text("Rescate Numérico en Metrorrey", font_title, WHITE, screen, WIDTH // 2, 60)
        # Rectángulo para "Datos"
        text_surface = font_button.render("Datos", True, WHITE)
        text_rect = text_surface.get_rect(center=(WIDTH - 148, 160))

        padding_x, padding_y = 20, 10
        rect = pygame.Rect(
            text_rect.left - padding_x,
            text_rect.top - padding_y,
            text_rect.width + padding_x * 2,
            text_rect.height + padding_y * 2
        )

        # Dibujar rectángulo base
        pygame.draw.rect(
            screen,
            GREEN,
            rect,
            border_top_left_radius=20,
            border_bottom_right_radius=20
        )

        # Dibujar texto encima
        screen.blit(text_surface, text_rect)

        # --- Vidas (corazón + número) ---
        try:
            heart_img = pygame.image.load("assets/heart.png")
            heart_img = pygame.transform.scale(heart_img, (30, 30))
        except FileNotFoundError:
            heart_img = None

        lives_y = rect.bottom + 25
        center_x = rect.centerx

        if heart_img:
            heart_rect = heart_img.get_rect(center=(center_x - 20, lives_y))
            screen.blit(heart_img, heart_rect)

        lives_text = font_button.render(str(game_state.vidas), True, BLACK)
        lives_rect = lives_text.get_rect(midleft=(center_x, lives_y))
        screen.blit(lives_text, lives_rect)

        # --- Puntos ---
        points_text = font_button.render(f"Puntos: {game_state.puntos}", True, BLACK)
        points_rect = points_text.get_rect(center=(center_x, rect.bottom + 70))
        screen.blit(points_text, points_rect)

    except FileNotFoundError:
        pass 
        draw_text("Rescate Numérico en Metrorrey", font_title, WHITE, screen, WIDTH // 2, 60)
        # Rectángulo para "Datos"
        text_surface = font_button.render("Datos", True, WHITE)
        text_rect = text_surface.get_rect(center=(WIDTH - 148, 160))

        padding_x, padding_y = 20, 10
        rect = pygame.Rect(
            text_rect.left - padding_x,
            text_rect.top - padding_y,
            text_rect.width + padding_x * 2,
            text_rect.height + padding_y * 2
        )

        # Dibujar rectángulo base
        pygame.draw.rect(
            screen,
            GREEN,
            rect,
            border_top_left_radius=20,
            border_bottom_right_radius=20
        )

        # Dibujar texto encima
        screen.blit(text_surface, text_rect)

        # --- Vidas (corazón + número) ---
        try:
            heart_img = pygame.image.load("assets/heart.png")
            heart_img = pygame.transform.scale(heart_img, (30, 30))
        except FileNotFoundError:
            heart_img = None

        lives_y = rect.bottom + 25
        center_x = rect.centerx

        if heart_img:
            heart_rect = heart_img.get_rect(center=(center_x - 20, lives_y))
            screen.blit(heart_img, heart_rect)

        lives_text = font_button.render(str(game_state.vidas), True, BLACK)
        lives_rect = lives_text.get_rect(midleft=(center_x, lives_y))
        screen.blit(lives_text, lives_rect)

        # --- Puntos ---
        points_text = font_button.render(f"Puntos: {game_state.puntos}", True, BLACK)
        points_rect = points_text.get_rect(center=(center_x, rect.bottom + 70))
        screen.blit(points_text, points_rect)


    # --- HUD inferior (centro) ---
    linea_actual = nivel["linea"]
    estacion_actual = nivel["estacion"]

    center_x = WIDTH // 2
    base_y = HEIGHT - 160

    # Texto: Línea actual
    linea_text = font_button.render(f"Linea Actual: {linea_actual}", True, WHITE)
    linea_rect = linea_text.get_rect(center=(center_x, base_y))
    screen.blit(linea_text, linea_rect)

    # Texto: Estación actual
    estacion_text = font_button.render(f"Estación Actual: {estacion_actual}", True, WHITE)
    estacion_rect = estacion_text.get_rect(center=(center_x, base_y + 40))
    screen.blit(estacion_text, estacion_rect)

    # --- Botones triangulares (cambiar nivel) ---
    tri_size = 30  # más grande

    # Triángulo izquierdo
    left_triangle = [
        (center_x - 260, base_y + 40),
        (center_x - 260 + tri_size, base_y + 40 - tri_size),
        (center_x - 260 + tri_size, base_y + 40 + tri_size)
    ]

    # Triángulo derecho
    right_triangle = [
        (center_x + 260, base_y + 40),
        (center_x + 260 - tri_size, base_y + 40 - tri_size),
        (center_x + 260 - tri_size, base_y + 40 + tri_size)
    ]

    # Detectar hover (usamos bounding box simple)
    left_rect = pygame.Rect(center_x - 260, base_y + 40 - tri_size, tri_size, tri_size * 2)
    right_rect = pygame.Rect(center_x + 260 - tri_size, base_y + 40 - tri_size, tri_size, tri_size * 2)

    left_color = (200, 200, 200) if left_rect.collidepoint(mouse_pos) else WHITE
    right_color = (200, 200, 200) if right_rect.collidepoint(mouse_pos) else WHITE

    pygame.draw.polygon(screen, left_color, left_triangle)
    pygame.draw.polygon(screen, right_color, right_triangle)

    # Click eventos
    # Click eventos
    if event.type == pygame.MOUSEBUTTONDOWN:

        # Nivel anterior
        if left_rect.collidepoint(mouse_pos):
            if game_state.nivel_actual > 0:
                game_state.nivel_actual -= 1
                SaveManager.guardar(game_state)

        # Siguiente nivel
        if right_rect.collidepoint(mouse_pos):
            if game_state.nivel_actual < game_state.ult_nivel_desbloqueado:
                game_state.nivel_actual += 1
                SaveManager.guardar(game_state)

    # Botón: Jugar
    button_width, button_height = 220, 60
    button_rect = pygame.Rect(0, 0, button_width, button_height)
    button_rect.center = (center_x, base_y + 110)

    # Hover
    if button_rect.collidepoint(mouse_pos):
        button_color = (200, 200, 200)
    else:
        button_color = WHITE

    pygame.draw.rect(screen, button_color, button_rect, border_radius=20)

    # Texto del botón
    jugar_text = font_button.render("Jugar", True, GREEN)
    jugar_rect = jugar_text.get_rect(center=button_rect.center)
    screen.blit(jugar_text, jugar_rect)

    # Click
    if event.type == pygame.MOUSEBUTTONDOWN:
        if button_rect.collidepoint(mouse_pos):
            return "select_metodo"

    # --- DIBUJADO OPTIMIZADO (Usando METRO_DATA_CENTRADO) ---
    # 1. Dibujar las líneas
    for linea_info in METRO_DATA_CENTRADO.values():
        color = linea_info["color"]
        puntos = linea_info["estaciones"]
        if len(puntos) > 1:
            pygame.draw.lines(screen, color, False, puntos, 6)

    # 2. Dibujar las estaciones (círculos)
    radio_estacion = 8
    for linea_info in METRO_DATA_CENTRADO.values():
        color = linea_info["color"]
        for x, y in linea_info["estaciones"]:
            pygame.draw.circle(screen, color, (x, y), radio_estacion)
            pygame.draw.circle(screen, WHITE, (x, y), radio_estacion, 2)
            
    # [El código de tus botones y títulos se mantiene igual...]