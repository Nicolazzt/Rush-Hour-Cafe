import pygame
from motor.juego_motor import MotorJuego
from modelo.cafeteria import Cafeteria
from ui.layout import PANEL_FINAL,BOTON_REINICIAR,RECT_COCINA,RECT_FREGADERO,RECT_MOSTRADOR,PANEL_DINERO,PANEL_PERDIDOS,PANEL_TIEMPO,BARRA_ABAJO,ZONA_DERECHA,ZONA_FILA,calcular_rects_mesas,calcular_rects_fila,calcular_rects_platos,calcular_rects_mano
from ui.dibujo import dibujar_mesas,dibujar_zona_lateral,dibujar_panel,dibujar_cliente,dibujar_platos_mostrador,dibujar_mano_mesera,dibujar_panel_fin
from modelo.excepciones import ErrorAccionInvalida
from modelo.acciones import TomarPedido,DejarComandas,RecogerPlato,EntregarPlato,Cobrar,RecogerSucio, LlevarAlTraste
from modelo.enums import EstadoMesa,FaseCliente,EstadoPartida
from constants import OBJETOS_EN_MANO

pygame.init()

cafe = Cafeteria(4)
motor = MotorJuego(cafe)

pantalla = pygame.display.set_mode((920,480))
reloj = pygame.time.Clock()

fuente = pygame.font.SysFont("Arial",16)

rects_mesas = calcular_rects_mesas(len(cafe.mesas))
rect_filas = calcular_rects_fila()
rect_platos= calcular_rects_platos(RECT_MOSTRADOR)


cliente_agarrado = None
mensaje = ""


rects_mano = calcular_rects_mano(BARRA_ABAJO, OBJETOS_EN_MANO)
run = True

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and motor.estado != EstadoPartida.JUGANDO:
                if BOTON_REINICIAR.collidepoint(event.pos):
                    cafe = Cafeteria(4)
                    motor = MotorJuego(cafe)
                    cliente_agarrado = None
                    mensaje = ""
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i in range(len(cafe.fila_puerta)):
                if rect_filas[i].collidepoint(event.pos):
                    cliente_agarrado = cafe.fila_puerta[i]

            if RECT_COCINA.collidepoint(event.pos):
                mensaje = ""
                try:
                    cafe.mesera.encolar_accion(DejarComandas(cafe.cocina))
                except ErrorAccionInvalida as error:
                    mensaje = str(error)

            if RECT_FREGADERO.collidepoint(event.pos):
                mensaje = ""
                try:
                    cafe.mesera.encolar_accion(LlevarAlTraste())
                except ErrorAccionInvalida as error:
                    mensaje = str(error)

            lista_pedidos_disponibles_mostrador = cafe.mostrador.pedidos_disponibles
            for i in range(len(lista_pedidos_disponibles_mostrador)):
                if rect_platos[i].collidepoint(event.pos):
                    mensaje = ""
                    try:
                        cafe.mesera.encolar_accion(RecogerPlato(lista_pedidos_disponibles_mostrador[i].mesa,cafe.mostrador))
                    except ErrorAccionInvalida as error:
                        mensaje = str(error)

            for i in range(len(rects_mesas)):
                if rects_mesas[i].collidepoint(event.pos):
                    mensaje = ""
                    try:
                        accion = None
                        if cafe.mesas[i].estado == EstadoMesa.SUCIA:
                            accion = RecogerSucio(cafe.mesas[i])
                        elif cafe.mesas[i].cliente is not None:
                            if cafe.mesas[i].cliente.fase == FaseCliente.LEYENDO_MENU:
                                accion = TomarPedido(cafe.mesas[i])
                            elif cafe.mesas[i].cliente.fase == FaseCliente.ESPERANDO_COMIDA:
                                accion = EntregarPlato(cafe.mesas[i])
                            elif cafe.mesas[i].cliente.fase == FaseCliente.ESPERANDO_CUENTA:
                                accion = Cobrar(cafe.mesas[i],cafe.caja)

                        if accion is not None:
                            cafe.mesera.encolar_accion(accion)
                    except ErrorAccionInvalida as error:
                        mensaje = str(error)

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if cliente_agarrado is not None:
                for i in range(len(rects_mesas)):
                    if rects_mesas[i].collidepoint(event.pos):
                        mensaje = ""
                        try:
                            motor.sentar_cliente(cliente_agarrado,cafe.mesas[i])
                        except ErrorAccionInvalida as error:
                            mensaje = str(error)

                cliente_agarrado = None

    #El reloj de pygame mide el tiempo y limita los FPS a 60
    milisegundos = reloj.tick(60)
    seg_transcurridos = milisegundos / 1000

    #La logica del juego avanza con esos segundos
    motor.tick(seg_transcurridos)

    pantalla.fill((235,245,252))

    dibujar_panel(pantalla,PANEL_DINERO)
    dibujar_panel(pantalla,PANEL_TIEMPO)
    dibujar_panel(pantalla,PANEL_PERDIDOS)
    dibujar_panel(pantalla,BARRA_ABAJO)

    dibujar_zona_lateral(pantalla,ZONA_DERECHA)
    dibujar_zona_lateral(pantalla,ZONA_FILA)

    dibujar_panel(pantalla,RECT_COCINA)
    dibujar_panel(pantalla,RECT_MOSTRADOR)
    dibujar_panel(pantalla,RECT_FREGADERO)

    dibujar_mesas(pantalla,fuente,cafe.mesas,rects_mesas)
    dibujar_cliente(pantalla,cafe.fila_puerta,rect_filas)
    dibujar_platos_mostrador(pantalla,fuente,cafe.mostrador.pedidos_disponibles,rect_platos)

    texto_dinero = fuente.render(f"DINERO: {int(cafe.caja.dinero)}$ / {motor.meta}$", True, (255,255,255)) 
    pantalla.blit(texto_dinero,(PANEL_DINERO.x + 10, PANEL_DINERO.y + 8))

    texto_tiempo = fuente.render(f"TIEMPO: {int(motor.tiempo)}", True, (255,255,255)) 
    pantalla.blit(texto_tiempo,(PANEL_TIEMPO.x + 10, PANEL_TIEMPO.y + 8))

    texto_perdidos = fuente.render(f"CLIENTES PERDIDOS: {motor.perdidos} / {motor.max_perdidos}", True, (255,255,255)) 
    pantalla.blit(texto_perdidos,(PANEL_PERDIDOS.x + 10, PANEL_PERDIDOS.y + 8))

    texto_cocina = fuente.render("Cocina", True, (255,255,255)) 
    pantalla.blit(texto_cocina,(RECT_COCINA.x + 10, RECT_COCINA.y + 8))

    texto_mostrador = fuente.render("Mostrador", True, (255,255,255)) 
    pantalla.blit(texto_mostrador,(RECT_MOSTRADOR.x + 10, RECT_MOSTRADOR.y + 8))

    texto_fregadero = fuente.render("Fregadero", True, (255,255,255)) 
    pantalla.blit(texto_fregadero,(RECT_FREGADERO.x + 10, RECT_FREGADERO.y + 8))

    if mensaje:
        texto_error = fuente.render(mensaje, True, (255,255,255))
        pantalla.blit(texto_error, (BARRA_ABAJO.x + 10, BARRA_ABAJO.y + 8))

    texto_mano = fuente.render("Mano:", True, (255, 255, 255))
    pantalla.blit(texto_mano, (rects_mano[0].left - 52, BARRA_ABAJO.y + 8))
    dibujar_mano_mesera(pantalla, fuente, cafe.mesera, rects_mano)

    if motor.estado != EstadoPartida.JUGANDO:
        dibujar_panel_fin(pantalla,fuente,PANEL_FINAL,BOTON_REINICIAR,motor.estado,motor.estrellas,cafe.caja.dinero,motor.meta)


    pygame.display.flip()

pygame.quit()