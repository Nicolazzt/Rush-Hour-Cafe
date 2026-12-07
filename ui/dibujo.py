import pygame
from modelo.enums import EstadoMesa,FaseCliente,EstadoPedido,EstadoPartida
from ui.layout import ZONA_FILA,calcular_rect_barra_paciencia
from modelo.mesa import Mesa
from modelo.cliente import ClienteTranquilo,ClienteApurado,ClienteExigente
from constants import UMBRAL_EXCELENTE,UMBRAL_NORMAL

def dibujar_panel(superficie,rect, color = (40,48,60)):
    pygame.draw.rect(superficie,color, rect, border_radius=8)
    pygame.draw.rect(superficie,(22, 34, 52), rect, width=2,border_radius=8)

def dibujar_zona_lateral(superficie,rect):
    pygame.draw.rect(superficie, (220,228,238),rect, border_radius=8)
    pygame.draw.rect(superficie,(22, 34, 52), rect, width = 2, border_radius=8)

COLORES_ESTADO_MESA = {
    EstadoMesa.LIBRE : (222,200,165),
    EstadoMesa.OCUPADA : (245,200,66),
    EstadoMesa.SUCIA : (139,90,43)
}

def dibujar_mesas(superficie,fuente,mesas,rects_mesas):
    for i  in range(len(mesas)):
        mesa = mesas[i]
        rect_mesa = rects_mesas[i]
        color_mesa = COLORES_ESTADO_MESA[mesa.estado]
        dibujar_panel(superficie, rect_mesa, color_mesa)
        dibujar_cliente_sentado(superficie,mesa,rect_mesa)
        dibujar_fase_cliente(superficie,fuente,mesa,rect_mesa)

COLORES_TIPO_CLIENTE = {
    ClienteTranquilo : (0,0,255),
    ClienteExigente : (255,140,0),
    ClienteApurado : (255,0,0)
}

def dibujar_cliente(superficie,fila_puerta,posiciones_asientos):
    for i in range(len(fila_puerta)):
        cliente = fila_puerta[i]
        color_cliente = COLORES_TIPO_CLIENTE[type(cliente)]
        pygame.draw.circle(superficie,color_cliente,(posiciones_asientos[i].center),16)
        pygame.draw.circle(superficie,(22,34,52),(posiciones_asientos[i].center),16,width=2)
        rect_barra = calcular_rect_barra_paciencia(posiciones_asientos[i])
        dibujar_barra_paciencia(superficie, rect_barra, cliente.porcentaje_paciencia)
       

def dibujar_cliente_sentado(superficie,mesa,rect_mesa):
    if mesa.cliente is not None:
        color_cliente = COLORES_TIPO_CLIENTE[type(mesa.cliente)]
        pygame.draw.circle(superficie,color_cliente,rect_mesa.center,16)
        pygame.draw.circle(superficie,(22,34,52),rect_mesa.center,16,width=2)

        if mesa.cliente.fase != FaseCliente.COMIENDO:
            rect_barra = calcular_rect_barra_paciencia(rect_mesa)
            dibujar_barra_paciencia(superficie, rect_barra, mesa.cliente.porcentaje_paciencia)

TEXTOS_FASE = {
    FaseCliente.LEYENDO_MENU : "Tomar pedido",
    FaseCliente.ESPERANDO_COMIDA : "Esperando comida",
    FaseCliente.COMIENDO : "Comiendo",
    FaseCliente.ESPERANDO_CUENTA : "Esperando cuenta y cobro"
}

def dibujar_fase_cliente(superficie,fuente,mesa,rect_mesa):
    if mesa.cliente is not None:
        texto = TEXTOS_FASE[mesa.cliente.fase]
        texto_fase = fuente.render(texto, True, (22,34,52) )
        superficie.blit(texto_fase, (rect_mesa.x, rect_mesa.bottom + 4))

def dibujar_platos_mostrador(superficie,fuente,lista_pedidos_disponibles,rects_platos):
    for i in range(len(lista_pedidos_disponibles)):
        pedido = lista_pedidos_disponibles[i]
        centro_plato = rects_platos[i].center
        pygame.draw.circle(superficie,(245,245,245),centro_plato,14)
        pygame.draw.circle(superficie,(22,34,52),centro_plato,14,width=2)
        texto_plato = fuente.render(f"{pedido.mesa.numero}", True, (22,34,52))
        rect_texto = texto_plato.get_rect(center=centro_plato)
        superficie.blit(texto_plato,rect_texto)

COLORES_ESTADO_PLATO = {
    EstadoPedido.EN_CAMINO_A_MESA: (245, 245, 245),
    EstadoPedido.EN_BANDEJA_PARA_LAVAR: (139, 90, 43),
}

def dibujar_mano_mesera(superficie, fuente, mesera, rects_mano):
    for hueco in rects_mano:
        pygame.draw.circle(superficie, (22, 34, 52), hueco.center, 12, width=2)

    posicion = 0
    for pedido in mesera.comandas:
        if posicion < len(rects_mano):
            rect = rects_mano[posicion]
            cuadro = pygame.Rect(0, 0, 18, 18)
            cuadro.center = rect.center
            dibujar_panel(superficie, cuadro, (255, 215, 70))
            texto = fuente.render(f"{pedido.mesa.numero}", True, (22, 34, 52))
            superficie.blit(texto, texto.get_rect(center=cuadro.center))
            posicion += 1

    for pedido in mesera.bandejas:
        if posicion < len(rects_mano):
            rect = rects_mano[posicion]
            color = COLORES_ESTADO_PLATO.get(pedido.estado, (245, 245, 245))
            pygame.draw.circle(superficie, color, rect.center, 12)
            pygame.draw.circle(superficie, (22, 34, 52), rect.center, 12, width=2)
            texto = fuente.render(f"{pedido.mesa.numero}", True, (22, 34, 52))
            superficie.blit(texto, texto.get_rect(center=rect.center))
            posicion += 1

ESTADOS_PARTIDA = {
    EstadoPartida.DERROTA_TIEMPO : "DERROTA. SE HA TERMINADO EL TIEMPO",
    EstadoPartida.DERROTA_PERDIDOS : "DERROTA. SE TE HAN ESCAPADO MUCHOS CLIENTES",
    EstadoPartida.VICTORIA : "VICTORIA! FIN DEL SERVICIO"
}

def dibujar_panel_fin(superficie,fuente,rect_panel_fin,rect_boton_reiniciar,estado,estrellas,dinero,meta):
    dibujar_panel(superficie,rect_panel_fin)
    texto_titulo = fuente.render(ESTADOS_PARTIDA.get(estado, "FIN DEL JUEGO"), True, (255,255,255))
    rect_titulo = texto_titulo.get_rect(center = (rect_panel_fin.centerx, rect_panel_fin.top + 30))
    superficie.blit(texto_titulo,rect_titulo)
    

    texto_dinero = fuente.render(f"DINERO: {int(dinero)}$ / {meta}$", True, (255,255,255)) 
    rect_dinero = texto_dinero.get_rect(center = (rect_panel_fin.centerx, rect_panel_fin.top + 75))
    superficie.blit(texto_dinero, rect_dinero)

    texto_estrellas = fuente.render(f"ESTRELLAS: {estrellas} / 3", True, (255,255,255)) 
    rect_estrellas = texto_estrellas.get_rect(center = (rect_panel_fin.centerx, rect_panel_fin.top + 115))
    superficie.blit(texto_estrellas, rect_estrellas)

    dibujar_panel(superficie,rect_boton_reiniciar,color=(0,128,0))
    texto_reiniciar = fuente.render("JUGAR DE NUEVO", True, (255,255,255))
    rect_reiniciar = texto_reiniciar.get_rect(center = rect_boton_reiniciar.center)
    superficie.blit(texto_reiniciar,rect_reiniciar)


def dibujar_barra_paciencia(superficie, rect_barra, porcentaje_paciencia):
    porcentaje_acotado = max(0, min(100, porcentaje_paciencia))
    ancho_relleno = int(rect_barra.width * (porcentaje_acotado / 100))

    if porcentaje_acotado > UMBRAL_EXCELENTE:
        color_relleno = (60, 190, 90)
    elif porcentaje_acotado >= UMBRAL_NORMAL:
        color_relleno = (235, 195, 50)
    else:
        color_relleno = (220, 65, 65)

    color_fondo = (45, 52, 64)
    color_borde = (22, 34, 52)

    pygame.draw.rect(superficie, color_fondo, rect_barra, border_radius=3)

    if ancho_relleno > 0:
        rect_relleno = pygame.Rect(
            rect_barra.x,
            rect_barra.y,
            ancho_relleno,
            rect_barra.height,
        )
        pygame.draw.rect(superficie, color_relleno, rect_relleno, border_radius=3)

    pygame.draw.rect(superficie, color_borde, rect_barra, width=1, border_radius=3)
        




    
        