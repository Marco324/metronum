import pygame
import time
import random

WHITE = (255, 255, 255)

def mostrar_select_metodo(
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

):
    screen.fill((30, 30, 30))

    # -----------------------------
    # VIDAS
    # -----------------------------
    try:
        heart_img = pygame.image.load("assets/heart.png")
        heart_img = pygame.transform.scale(heart_img, (35, 35))
        screen.blit(heart_img, (WIDTH - 170, 20))
    except:
        pass

    vidas_text = font_title.render(
        str(game_state.vidas),
        True,
        WHITE
    )

    screen.blit(vidas_text, (WIDTH - 125, 25))

    # -----------------------------
    # TEMPORIZADOR
    # -----------------------------
    duracion_nivel = 1800

    elapsed_time = int(time.time() - start_time)

    remaining_time = duracion_nivel - elapsed_time

    if remaining_time < 0:
        remaining_time = 0

    minutos = remaining_time // 60
    segundos = remaining_time % 60

    timer_text = font_title.render(
        f"{minutos:02}:{segundos:02}",
        True,
        WHITE
    )

    screen.blit(timer_text, (WIDTH - 300, 25))

    # -----------------------------
    # LÍNEA Y ESTACIÓN
    # -----------------------------
    linea_text = font_button.render(
        f"Línea: {nivel['linea']}",
        True,
        WHITE
    )

    estacion_text = font_button.render(
        f"Estación: {nivel['estacion']}",
        True,
        WHITE
    )

    screen.blit(linea_text, (30, 20))
    screen.blit(estacion_text, (30, 55))

    # -----------------------------
    # DESCRIPCIÓN DEL NIVEL
    # -----------------------------
    descripcion = nivel["descripcion"]

    max_width = WIDTH - 120

    palabras = descripcion.split(' ')
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        prueba_linea = linea_actual + palabra + " "

        ancho_texto = font_button.size(prueba_linea)[0]

        if ancho_texto <= max_width:
            linea_actual = prueba_linea
        else:
            lineas.append(linea_actual)
            linea_actual = palabra + " "

    lineas.append(linea_actual)

    y_offset = 120

    for linea in lineas:
        descripcion_text = font_button.render(
            linea.strip(),
            True,
            WHITE
        )

        descripcion_rect = descripcion_text.get_rect(
            center=(WIDTH // 2, y_offset)
        )

        screen.blit(descripcion_text, descripcion_rect)

        y_offset += 35

    # -----------------------------
    # IMAGEN DE LA TABLA
    # -----------------------------
    try:
        tabla_img = pygame.image.load(nivel["tabla_img"])

        tabla_img = pygame.transform.scale(
            tabla_img,
            (500, 300)
        )

        tabla_rect = tabla_img.get_rect(
            center=(WIDTH // 2, y_offset + 170)
        )

        screen.blit(tabla_img, tabla_rect)

    except:
        pass

    # -----------------------------
    # SELECCIÓN DE MÉTODO
    # -----------------------------
    titulo_metodo = font_title.render(
        "¿Qué método aplica para este problema?",
        True,
        WHITE
    )

    titulo_rect = titulo_metodo.get_rect(
        center=(WIDTH // 2, y_offset + 380)
    )

    screen.blit(titulo_metodo, titulo_rect)

    opciones_data = nivel["seleccion_metodo"][0]

    if "opciones_mezcladas" not in nivel:
        opciones = [
            opciones_data["correcto"],
            opciones_data["incorrecto1"],
            opciones_data["incorrecto2"],
            opciones_data["incorrecto3"]
        ]

        random.shuffle(opciones)

        nivel["opciones_mezcladas"] = opciones

    opciones = nivel["opciones_mezcladas"]


    correct_option = opciones_data["correcto"]

    start_y = y_offset + 450

    for i, opcion in enumerate(opciones):
        button_rect = pygame.Rect(0, 0, 320, 60)

        if i % 2 == 0:
            button_rect.center = (
                WIDTH // 2 - 190,
                start_y + (i // 2) * 100
            )
        else:
            button_rect.center = (
                WIDTH // 2 + 190,
                start_y + (i // 2) * 100
            )

        button_color = (45, 45, 45)

        if button_rect.collidepoint(mouse_pos):
            button_color = (70, 70, 70)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_rect.collidepoint(mouse_pos):
                if opcion == correct_option:
                    button_color = (0, 170, 0)
                else:
                    button_color = (170, 0, 0)

        pygame.draw.rect(
            screen,
            button_color,
            button_rect,
            border_radius=12
        )

        texto_opcion = font_button.render(
            opcion,
            True,
            WHITE
        )

        texto_rect = texto_opcion.get_rect(
            center=button_rect.center
        )

        screen.blit(texto_opcion, texto_rect)