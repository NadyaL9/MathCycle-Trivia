import pygame
import random

WIDTH = 650
HEIGHT = 420

TITLE = "MathCycle Trivia"
FPS = 30

# --- BASE DE DATOS DE TRIVIA (ERA 1) ---
BANCO_PREGUNTAS = {
    "Era 1": {
        "pregunta_facil": [
            {"pregunta": "If an Egyptian farmer has 15 sacks of grain and sells 7, how many are left?", "opciones": ["8", "10", "7", "5"], "correcta": "8"},
            {"pregunta": "A square garden has a side of 5 meters. What is its perimeter?", "opciones": ["20", "25", "15", "10"], "correcta": "20"},
            {"pregunta": "How many sides does a pentagon have?", "opciones": ["5", "6", "4", "8"], "correcta": "5"},
            {"pregunta": "What is 12 times 3?", "opciones": ["36", "30", "42", "24"], "correcta": "36"},
            {"pregunta": "If you have 20 Greek drachmas and divide them among 4 friends, how many does each get?", "opciones": ["5", "4", "10", "2"], "correcta": "5"},
            {"pregunta": "What is the next number in the sequence: 2, 4, 6, 8, ...?", "opciones": ["10", "12", "9", "11"], "correcta": "10"},
            {"pregunta": "How many degrees are in a right angle?", "opciones": ["90", "180", "45", "360"], "correcta": "90"},
            {"pregunta": "If a triangle has sides of 3cm, 4cm, and 5cm, what is the sum of its sides?", "opciones": ["12", "15", "10", "7"], "correcta": "12"},
            {"pregunta": "What is half of 100?", "opciones": ["50", "25", "75", "40"], "correcta": "50"},
            {"pregunta": "How many vertices does a cube have?", "opciones": ["8", "6", "12", "4"], "correcta": "8"}
        ],
        "pregunta_dificil": [
            {"pregunta": "In a right triangle, if the legs are 3 and 4, what is the length of the hypotenuse?", "opciones": ["5", "7", "6", "12"], "correcta": "5"},
            {"pregunta": "What is the area of a triangle with a base of 10 and a height of 6?", "opciones": ["30", "60", "15", "20"], "correcta": "30"},
            {"pregunta": "Solve for x: 2x + 10 = 30.", "opciones": ["10", "20", "5", "15"], "correcta": "10"},
            {"pregunta": "If the radius of a circle is 7, what is its diameter?", "opciones": ["14", "49", "7", "21"], "correcta": "14"},
            {"pregunta": "What is the square root of 81?", "opciones": ["9", "7", "8", "10"], "correcta": "9"},
            {"pregunta": "A rectangular temple floor is 12 by 5 meters. What is its total area?", "opciones": ["60", "17", "34", "50"], "correcta": "60"},
            {"pregunta": "How many degrees is the sum of all internal angles in a triangle?", "opciones": ["180", "360", "90", "270"], "correcta": "180"},
            {"pregunta": "If a column is 10 meters tall and casts a shadow of 10 meters, what is the angle of the sun?", "opciones": ["45", "90", "30", "60"], "correcta": "45"},
            {"pregunta": "What is the volume of a box with sides 2, 3, and 4?", "opciones": ["24", "9", "12", "18"], "correcta": "24"},
            {"pregunta": "If 3 apples cost 15 coins, how much do 7 apples cost?", "opciones": ["35", "30", "45", "25"], "correcta": "35"}
        ],
        "historia_mat": [
            {"pregunta": "Which civilization used 'Cuneiform' script on clay tablets for math?", "opciones": ["Babylonians", "Egyptians", "Greeks", "Romans"], "correcta": "Babylonians"},
            {"pregunta": "The Rhind Papyrus is a famous math document from which ancient land?", "opciones": ["Egypt", "Greece", "India", "China"], "correcta": "Egypt"},
            {"pregunta": "What giant stone structures in Giza required advanced geometry to build?", "opciones": ["Pyramids", "Temples", "Obelisks", "Sphinx"], "correcta": "Pyramids"},
            {"pregunta": "The Babylonians used a 'Base-60' system. We still use it today to measure what?", "opciones": ["Time", "Distance", "Weight", "Temperature"], "correcta": "Time"},
            {"pregunta": "Which ancient civilization is credited with inventing the Abacus?", "opciones": ["Sumerians", "Aztecs", "Incas", "Mayans"], "correcta": "Sumerians"},
            {"pregunta": "What Greek city was the home of the Great Library?", "opciones": ["Alexandria", "Athens", "Sparta", "Thebes"], "correcta": "Alexandria"},
            {"pregunta": "Before paper, what material from river plants did Egyptians write math on?", "opciones": ["Papyrus", "Vellum", "Stone", "Wood"], "correcta": "Papyrus"},
            {"pregunta": "Thales of Miletus famously predicted what celestial event using math?", "opciones": ["Solar Eclipse", "Comet", "Lunar Eclipse", "Supernova"], "correcta": "Solar Eclipse"},
            {"pregunta": "What was the first tool used by humans for counting (found in Africa)?", "opciones": ["Ishango Bone", "Abacus", "Calculator", "Sundial"], "correcta": "Ishango Bone"},
            {"pregunta": "Which ancient culture developed the 'Golden Ratio' used in the Parthenon?", "opciones": ["Greeks", "Romans", "Persians", "Egyptians"], "correcta": "Greeks"}
        ],
        "mat_preg": [ # Mapeado a Mathematicians (Biografía)
            {"pregunta": "Who allegedly shouted 'Eureka!' after discovering volume in a bathtub?", "opciones": ["Archimedes", "Euclid", "Pythagoras", "Plato"], "correcta": "Archimedes"},
            {"pregunta": "Which mathematician is known as the 'Father of Geometry'?", "opciones": ["Euclid", "Thales", "Newton", "Euler"], "correcta": "Euclid"},
            {"pregunta": "This philosopher believed 'Everything is Number'?", "opciones": ["Pythagoras", "Socrates", "Aristotle", "Hypatia"], "correcta": "Pythagoras"},
            {"pregunta": "Who was the first famous female mathematician?", "opciones": ["Hypatia", "Ada Lovelace", "Marie Curie", "Cleopatra"], "correcta": "Hypatia"},
            {"pregunta": "Who used a stick and a shadow to measure the Earth's circumference?", "opciones": ["Eratosthenes", "Ptolemy", "Galileo", "Copernicus"], "correcta": "Eratosthenes"},
            {"pregunta": "What vegetable were the Pythagoreans famously afraid of?", "opciones": ["Beans", "Carrots", "Onions", "Broccoli"], "correcta": "Beans"},
            {"pregunta": "Archimedes defended which city using 'Heat Rays'?", "opciones": ["Syracuse", "Rome", "Troy", "Carthage"], "correcta": "Syracuse"},
            {"pregunta": "Who is considered the very first 'Mathematician' in history?", "opciones": ["Thales", "Euclid", "Archimedes", "Pythagoras"], "correcta": "Thales"},
            {"pregunta": "Which mathematician died defending his drawings from a Roman soldier?", "opciones": ["Archimedes", "Eudoxus", "Aristarchus", "Heron"], "correcta": "Archimedes"},
            {"pregunta": "Eudoxus created the first model of what using math?", "opciones": ["Solar System", "Anatomy", "Architecture", "Shipbuilding"], "correcta": "Solar System"}
        ],
        "preg_concepto": [
            {"pregunta": "What do we call a number that can only be divided by 1 and itself?", "opciones": ["Prime Number", "Even Number", "Odd Number", "Fraction"], "correcta": "Prime Number"},
            {"pregunta": "What is the name of the ratio between a circle's circumference and diameter?", "opciones": ["Pi", "Phi", "Delta", "Sigma"], "correcta": "Pi"},
            {"pregunta": "A 'Tetrahedron' is a pyramid with how many faces?", "opciones": ["4", "5", "6", "3"], "correcta": "4"},
            {"pregunta": "What is the term for a 10-sided polygon?", "opciones": ["Decagon", "Octagon", "Hexagon", "Dodecagon"], "correcta": "Decagon"},
            {"pregunta": "In geometry, what do you call two lines that never meet?", "opciones": ["Parallel", "Perpendicular", "Tangent", "Intersecting"], "correcta": "Parallel"},
            {"pregunta": "What is the 'Golden Ratio' approx value used in ancient art?", "opciones": ["1.618", "3.141", "2.718", "1.414"], "correcta": "1.618"},
            {"pregunta": "What do we call a shape where all sides and angles are equal?", "opciones": ["Regular Polygon", "Irregular", "Rectangle", "Trapezoid"], "correcta": "Regular Polygon"},
            {"pregunta": "What is the longest side of a right-angled triangle called?", "opciones": ["Hypotenuse", "Adjacent", "Opposite", "Vertex"], "correcta": "Hypotenuse"},
            {"pregunta": "What do you call the distance from the center of a circle to its edge?", "opciones": ["Radius", "Diameter", "Chord", "Arc"], "correcta": "Radius"},
            {"pregunta": "What Greek word means 'Earth Measurement'?", "opciones": ["Geometry", "Geography", "Geology", "Geodesy"], "correcta": "Geometry"}
        ]
    }
}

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
tipos_casillas = ["pregunta_facil", "bonus_recompensa", "pregunta_dificil", "ayuda_mat","historia_mat", "mat_preg", "preg_concepto"]

# Lista de variables
centro_x = 325
centro_y = 210
texto_dado = "?"
indice_posicion_actual = 0 # Indice de la casilla del jugador (0 = meta)
resultado_dado = 0   # Último número obtenido (mostrará '?' al inicio)
is_rolling = False   # Bandera para controlar la animación del dado
duracion_animacion_dado = 15 # Duración de la animación en frames (aproximadamente 0.5 segundos)
tiempo_animacion_dado_actual = 0
# Variable para la funcionalidad del juego
ciclo_actual = "Era 1"
pregunta_activa = None
mostrar_interfaz_trivia = False
tipo_casilla_actual = None
rectangulos_opciones = [] # Guardará las áreas donde se puede hacer clic
puntos_jugador = 0

# Nuevas variables para el Teletransporte
estado_jugador = "reposo"
frame_anim_jugador = 0
duracion_anim_jugador = 8 # Cuántos frames dura cada fase de la animación

# Lista de Actors
background = Actor("tablero")
boton_dado = Actor("boton_dado", (327,330))
boton_roll = Actor("boton_roll", (327,375))
jugador = Actor("player", midbottom = coordenadas_casillas[0])
jugador.anchor = ("center", "bottom")
bg_preg_grande = Actor("fondo_preg_grande", center = (325,210))
moneda_img = Actor("aureum_img",(30,30))
boton_tienda = Actor("tienda", center = (45, 375))
boton_enciclopedia = Actor("enciclopedia", center = (605, 375))
logo = Actor("logo", center = (325, 55))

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

def preparar_pregunta(tipo):
    global pregunta_activa, mostrar_interfaz_trivia
    # Solo buscamos si el tipo de casilla existe en nuestro banco de preguntas
    if tipo in BANCO_PREGUNTAS[ciclo_actual]:
        lista_opciones = BANCO_PREGUNTAS[ciclo_actual][tipo]
        pregunta_activa = random.choice(lista_opciones)
        mostrar_interfaz_trivia = True
        print(f"Pregunta: {pregunta_activa['pregunta']}")
    else:
        pregunta_activa = None # Casillas como 'meta' o 'bonus' no tienen pregunta

def verificar_respuesta(opcion_elegida):
    global pregunta_activa, mostrar_interfaz_trivia, puntos_jugador

    if opcion_elegida == pregunta_activa["correcta"]:
        print("Correct! Well done.")
        # Bonificacion
        puntos_jugador += 10
        print(f"+10 Aureums. Total: {puntos_jugador}")
    else:
        print(f"Wrong! The correct answer was: {pregunta_activa['correcta']}")
        # Aquí puedes penalizar al jugador
        puntos_jugador = max(0, puntos_jugador - 5)
        print("Incorrect. You lost 5 Aureums.")

    # Limpiar la pregunta para volver al mapa
    pregunta_activa = None
    mostrar_interfaz_trivia = False

def draw_era_display():
    # El nombre de la era (puedes usar una variable aquí)
    era_label = "CURRENT ERA:"
    era_name = "THE AWAKENING OF GEOMETRY"

    # COORDENADAS: Ajusta estas según el centro de tu círculo derecho
    # Si tu pantalla es de 800x600, el centro derecho suele ser x=600
    center_x = 480
    center_y = 210
    max_width = 160

    # 1. Dibujar el título pequeño arriba "CURRENT ERA"
    screen.draw.text(
        era_label,
        center=(center_x, center_y - 40),
        fontsize=20,
        sysfontname="arial",
        color="white", # Azul clarito
        bold=True
    )

    # 2. Dibujar el nombre de la Era con resplandor
    # Reducimos el fontsize a 24 para que no se corte
    for offset in range(2, 0, -1):
        screen.draw.text(
            era_name,
            center=(center_x, center_y),
            fontsize=24,
            sysfontname="arial",
            color=(0, 255, 255),
            alpha=0.2,
            owidth=offset,
            ocolor=(0, 255, 255),
            width=max_width,
            align="center"
        )

    # 3. Texto principal
    screen.draw.text(
        era_name,
        center=(center_x, center_y),
        fontsize=24,
        sysfontname="arial",
        color="white",
        bold=True,
        width=max_width,
        align="center"
    )

def on_mouse_down(pos):
    # Variantes necesarias para el código del dado
    global is_rolling, tiempo_animacion_dado_actual, resultado_dado, duracion_animacion_dado
    # Variable jugabilidad
    global mostrar_interfaz_trivia

    # SI HAY TRIVIA: Detectar clic en las opciones
    if mostrar_interfaz_trivia:
        for i, rect in enumerate(rectangulos_opciones):
            if rect.collidepoint(pos):
                verificar_respuesta(pregunta_activa["opciones"][i])
                return # Salir para no activar el dado accidentalmente

    # Solo permite tirar si el dado no está ya en animación
    if not is_rolling and estado_jugador == "reposo" and boton_roll.collidepoint(pos) and not mostrar_interfaz_trivia:
        is_rolling = True
        tiempo_animacion_dado_actual = 0
        resultado_dado = random.randint(1, 4)

def update():
    # Variables necesarias de la animación del dado
    global is_rolling, tiempo_animacion_dado_actual
    # Variables para la animación del jugador
    global indice_posicion_actual, estado_jugador, frame_anim_jugador
    # Variables dinamica casillas
    global tipo_casilla_actual

    # 1. Logica del dado
    if is_rolling:
        tiempo_animacion_dado_actual += 1
        if tiempo_animacion_dado_actual >= duracion_animacion_dado:
            is_rolling = False
            estado_jugador = "agacharse_1"
            frame_anim_jugador = 0

    # 2. Logica de Animacion de Teletransporte
    if estado_jugador != "reposo":
        frame_anim_jugador += 1

        if estado_jugador == "agacharse_1":
            jugador.image = "player_anim1_5"
            if frame_anim_jugador >= duracion_anim_jugador:
                estado_jugador = "saltar"
                frame_anim_jugador = 0

        elif estado_jugador == "saltar":
            jugador.image = "player_anim2"
            if frame_anim_jugador >= duracion_anim_jugador:
                estado_jugador = "particulas_1"
                frame_anim_jugador = 0

        elif estado_jugador == "particulas_1":
            jugador.image = "player_anim3"
            if frame_anim_jugador >= duracion_anim_jugador:
                indice_posicion_actual = (indice_posicion_actual + resultado_dado) % len(casillas)
                jugador.pos = casillas[indice_posicion_actual].pos
                estado_jugador = "particulas_2"
                frame_anim_jugador = 0

        elif estado_jugador == "particulas_2":
            jugador.image = "player_anim3"
            if frame_anim_jugador >= duracion_anim_jugador:
                estado_jugador = "cayendo"
                frame_anim_jugador = 0

        elif estado_jugador == "cayendo":
            jugador.image = "player_anim4"
            if frame_anim_jugador >= duracion_anim_jugador:
                estado_jugador = "agacharse_2"
                frame_anim_jugador = 0

        elif estado_jugador == "agacharse_2":
            jugador.image = "player_anim1_5"
            if frame_anim_jugador >= duracion_anim_jugador:
                estado_jugador = "reposo"
                jugador.image = "player"
                frame_anim_jugador = 0

                # --- ACTIVAR TRIVIA ---
                tipo_casilla_actual = casillas[indice_posicion_actual].image
                preparar_pregunta(tipo_casilla_actual)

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

    # BOTONES Y LOGO
    boton_tienda.draw()
    boton_enciclopedia.draw()
    logo.draw()
    draw_era_display()

    # Determinar qué texto mostrar en el dado
    if is_rolling:
        # Si está tirando, muestra un número aleatorio rápidamente
        texto_dado = str(random.randint(1, 4))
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

    # --- MOSTRAR PREGUNTA ---
    if pregunta_activa and mostrar_interfaz_trivia:
        # Dibujar un rectángulo de fondo para la pregunta
        bg_preg_grande.draw()
        screen.draw.text(pregunta_activa["pregunta"], center=(325, 140),width=330, align="center", color="white", fontsize=30)

        #Dibujar logo de la pregunta
        imagen_objeto = getattr(images, tipo_casilla_actual)
        imagen_grande = pygame.transform.scale(imagen_objeto, (60, 60))
        screen.blit(imagen_grande, imagen_grande.get_rect(center=(325, 70)))


        # Dibujar las 4 opciones
        rectangulos_opciones.clear() # Limpiar lista de clics previa

        max_caracteres = max(len(opt) for opt in pregunta_activa["opciones"])
        ancho_rect = (max_caracteres * 12) + 20 # 20px de margen interno
        alto_rect = 35
        centro_y_opciones = 230
        espacio_centro_x = 20   # Separación desde el centro
        separacion_y = 50       # Separación entre centros de filas

        for i, opcion in enumerate(pregunta_activa["opciones"]):
        # Determinar columna (0-izquierda o 1-derecha) y fila (0 o 1)
            columna = i % 2
            fila = i // 2

            if columna == 0:
                x_pos = centro_x - espacio_centro_x - ancho_rect
            else:
                x_pos = centro_x + espacio_centro_x

            y_pos = centro_y_opciones + (fila * separacion_y) - (alto_rect // 2)

            # Crear y agregar el rectangulo
            rect_opc = Rect((x_pos, y_pos), (ancho_rect, alto_rect))
            rectangulos_opciones.append(rect_opc)

            # Dibujar
            pygame.draw.rect(screen.surface, (221, 221, 223), rect_opc, border_radius=10)
            borde_grueso = Rect(rect_opc.x - 3, rect_opc.y - 3, rect_opc.width + (3*2), rect_opc.height + (3*2))
            pygame.draw.rect(screen.surface, (0, 255, 255), borde_grueso, border_radius=12, width=2)
            screen.draw.text(f"{opcion}", center=rect_opc.center, color=(31, 63, 85), fontsize=24)


    # -- DIBUJO DE LAS MONEDAS --
    texto_monedas = str(puntos_jugador)
    ancho_numero = len(texto_monedas) * 15

    padding_izquierdo = 30  # Espacio grande para el logo o equilibrio visual
    padding_derecho = 15    # Espacio más ajustado a la derecha
    ancho_total_bg = ancho_numero + padding_izquierdo + padding_derecho

    # Coordenadas base (Lado izquierdo de la pantalla)
    pos_x = 20
    pos_y = 15
    alto_bg = 30

    # Fondo
    rect_moneda = Rect((pos_x, pos_y), (ancho_total_bg, alto_bg))
    pygame.draw.rect(screen.surface, (1, 61, 101), rect_moneda, border_radius=10)
    pygame.draw.rect(screen.surface, (0, 255, 255), rect_moneda, width=2, border_radius=10)

    # Dibujar el número "arrinconado" a la derecha
    screen.draw.text(texto_monedas, right = pos_x + ancho_total_bg - padding_derecho, centery = pos_y + (alto_bg // 2), color="white", fontsize=30, scolor="black")
    moneda_img.draw()


