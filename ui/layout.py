import pygame
from modelo.enums import EstadoMesa

#HUD superior

#Dinero y Meta (Izquierda)
PANEL_DINERO = pygame.Rect(12,6,260,36)

#Tiempo (Centro)
PANEL_TIEMPO = pygame.Rect(PANEL_DINERO.right + 12,6,250,36) 

#Clientes Perdidos (Derecha)
PANEL_PERDIDOS = pygame.Rect(PANEL_TIEMPO.right + 12,6,362,36)

#Resto de zonas del mapa

BARRA_ABAJO = pygame.Rect(12,432,896,36)
ZONA_FILA = pygame.Rect(12,54,170,366)
ZONA_DERECHA = pygame.Rect(678,54,230,366)

ZONA_MESAS = pygame.Rect(194,54,472,366)

ANCHO_CELDA = ZONA_MESAS.width // 2 
ALTO_CELDA = ZONA_MESAS.height // 2

def calcular_rects_mesas(num_mesas):
    rects = []
    for i in range(num_mesas):
        columna = i % 2
        fila = i // 2

        celda_x = ZONA_MESAS.x + columna * ANCHO_CELDA
        celda_y = ZONA_MESAS.y + fila * ALTO_CELDA

        mesa_x = celda_x + (ANCHO_CELDA - 70) // 2
        mesa_y = celda_y + (ALTO_CELDA - 70) // 2

        rects.append(pygame.Rect(mesa_x,mesa_y,70,70)) # los 70 son el ancho y alto de las mesas

    return rects

PASO_CLIENTE = 45

def calcular_rects_fila():
    espacios_disponibles = ZONA_FILA.height // PASO_CLIENTE
    rects_fila = []
    for i in range(espacios_disponibles):
        x = ZONA_FILA.centerx - 40 // 2
        y = ZONA_FILA.y + 11 + (i*PASO_CLIENTE)

        hueco = pygame.Rect(x,y,40,40)

        rects_fila.append(hueco)

    return rects_fila

#Divisiones de la ZONAR_DERECHA
ancho_zona = ZONA_DERECHA.width - (2*10)
ancho_mitad = (ancho_zona-10) // 2
#Cocina Superior
RECT_COCINA = pygame.Rect(ZONA_DERECHA.x + 10, ZONA_DERECHA.y + 10, ancho_zona,108)
RECT_MOSTRADOR = pygame.Rect(ZONA_DERECHA.x + 10, RECT_COCINA.bottom + 10,ancho_zona,108)
RECT_FREGADERO = pygame.Rect(ZONA_DERECHA.x + 10, RECT_MOSTRADOR.bottom + 10,ancho_zona ,108)
#Los 10 que se encuentran en cada operacion son el margen de la zona derecha y la separacion entre las Zonas de la derecha, ambas tienen el mismo valor

def calcular_rects_platos(rect_mostrador,cantidad=4):
    rects_platos=[]
    espacio_plato = 36
    x_inicial = rect_mostrador.x + 22
    y_plato = rect_mostrador.centery + 8

    for i in range(cantidad):
        rect = pygame.Rect((0,0,40,40))
        rect.center = (x_inicial + i * espacio_plato, y_plato)
        rects_platos.append(rect)

    return rects_platos

def calcular_rects_mano(rect_barra, cantidad, tamano=28, separacion=34, margen_der=16):
    rects = []
    # De derecha a izquierda: último hueco cerca de rect_barra.right
    x_ultimo = rect_barra.right - margen_der - (tamano // 2)
    y_centro = rect_barra.centery

    for i in range(cantidad):
        rect = pygame.Rect(0, 0, tamano, tamano)
        rect.center = (x_ultimo - (cantidad - 1 - i) * separacion, y_centro)
        rects.append(rect)

    return rects

PANEL_FINAL = pygame.Rect(0,0,460,250)
BOTON_REINICIAR = pygame.Rect(0,0,150,38) 

PANEL_FINAL.center = (920 // 2, 480 // 2)
BOTON_REINICIAR.center = (PANEL_FINAL.centerx,PANEL_FINAL.bottom - 32)

def calcular_rect_barra_paciencia(rect_zona, ancho=36, alto=6, separacion=4):
    rect_barra = pygame.Rect(0, 0, ancho, alto)
    rect_barra.centerx = rect_zona.centerx
    rect_barra.bottom = rect_zona.top - separacion
    return rect_barra






