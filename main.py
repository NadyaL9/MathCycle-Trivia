import random
WIDTH = 650
HEIGHT = 420

TITLE = "MathCycle Trivia"
FPS = 30

# --- CONFIGURACION DEL CAMINO ---
# Puntos clave sobre el camino luminoso
coordenadas_casillas = [
    (327, 210), # centro
    (355, 243), (382, 277), (409, 312), (439, 344), (479, 364), (522, 357),(557, 331), (581, 295), (597, 253), # Curva inferior derecha
    (602, 210),  # centro derecho
    (597, 166), (583, 124), (557, 87), (522, 63), (479, 58), (441, 78), (411, 110), (384, 144), (356, 178),  # Curva superior derecha
    (301, 247), (274, 281), (247, 313), (216, 345), (175, 364), (131, 357),(95, 331), (69, 295), (53, 253), # Curva inferior izquierdao
    (48, 210), # centro izquierdo
    (53, 166), (69, 124), (95, 87), (131, 63), (175, 58), (216, 78), (247, 110), (274, 144), (301, 178), # Curva superior izquierda
]

# Lista para guardar listas vacías
casillas = []

# Tipos de casillas disponibles
tipos_casillas = ["pregunta_facil", "bonus_recompensa", "pregunta_dificil", "ayuda_mat"]

# Lista de variables
texto_dado = "?"
indice_posicion_actual = 0 # Indice de la casilla del jugador (0 = meta)
resultado_dado = 0   # Último número obtenido (mostrará '?' al inicio)
is_rolling = False   # Bandera para controlar la animación del dado
duracion_animacion_dado = 15 # Duración de la animación en frames (aproximadamente 0.5 segundos)
tiempo_animacion_dado_actual = 0

# Lista de Actors
background = Actor("tablero")
boton_dado = Actor("boton_dado", (327,330))
boton_roll = Actor("boton_roll", (327,375))
jugador = Actor("player", midbottom = coordenadas_casillas[0])

def generar_camino():
    global casillas

    # Usamos 'enumerate' para obtener 'i' (indice) y 'coordenada' al mismo tiempo
    for i, coordenada in enumerate(coordenadas_casillas):
        x, y = coordenada

        # --- Lógica de tipos de casilla ---
        if i == 0:
            tipo = "meta"
        else:
            tipo = random.choice(tipos_casillas)

        nuevo_actor = Actor(tipo)
        nuevo_actor.pos = (x, y)
        casillas.append(nuevo_actor)

# Ejecutamos la funcion una vez al inicio
generar_camino()

def mover_jugador(pasos):
    # Calcula y aplica la nueva posición del jugador.
    global indice_posicion_actual
    num_casillas = len(casillas)
    indice_posicion_actual = (indice_posicion_actual + pasos) % num_casillas

    jugador.pos = casillas[indice_posicion_actual].pos

def on_mouse_down(pos):
    # Variantes necesarias para el código del dado
    global is_rolling, tiempo_animacion_dado_actual, resultado_dado, duracion_animacion_dado

    # Solo permite tirar si el dado no está ya en animación
    if not is_rolling and boton_roll.collidepoint(pos):
        is_rolling = True
        tiempo_animacion_dado_actual = 0
        resultado_dado = random.randint(1, 6)

def update():
    # Variables necesarias de la animaci+on del dado
    global is_rolling, tiempo_animacion_dado_actual

    if is_rolling:
        tiempo_animacion_dado_actual += 1

        if tiempo_animacion_dado_actual >= duracion_animacion_dado:
            # La animación ha terminado
            is_rolling = False
            tiempo_animacion_dado_actual = 0
            # Mover la ficha solo cuando la animación termina
            mover_jugador(resultado_dado)

def draw():
    background.draw()
    # Dibujamos todas las casillas
    for casilla in casillas:
        casilla.draw()

    # Dibujamos el jugador en último lugar para que esté ENCIMA de la casilla.
    jugador.draw()

    # --- DIBUJO DEL DADO Y BOTÓN ---
    boton_dado.draw()
    boton_roll.draw()

    # Determinar qué texto mostrar en el dado
    if is_rolling:
        # Si está tirando, muestra un número aleatorio rápidamente
        texto_dado = str(random.randint(1, 6))
    elif resultado_dado > 0:
        # Si ya se tiró y terminó, muestra el resultado final
        texto_dado = str(resultado_dado)
    else:
        # Antes de la primera tirada
        texto_dado = "?"

    # Dibujar el texto del dado
    screen.draw.text(
        texto_dado,
        center = boton_dado.pos, # Posición centrada en el actor del dado
        color="white",
        fontsize=50
    )

    # Dibujar el texto del botón "ROLL"
    screen.draw.text(
        "ROLL",
        center = boton_roll.pos,
        color= "white",
        fontsize=23
    )

