import pygame
from modelo.enums import EstadoMesa,FaseCliente
from ui.layout import ZONA_FILA
from modelo.mesa import Mesa
from modelo.cliente import ClienteTranquilo,ClienteApurado,ClienteExigente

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

def dibujar_cliente_sentado(superficie,mesa,rect_mesa):
    if mesa.cliente is not None:
        color_cliente = COLORES_TIPO_CLIENTE[type(mesa.cliente)]
        pygame.draw.circle(superficie,color_cliente,rect_mesa.center,16)
        pygame.draw.circle(superficie,(22,34,52),rect_mesa.center,16,width=2)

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



        




    
        