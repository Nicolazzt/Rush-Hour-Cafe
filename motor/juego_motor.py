from modelo.cafeteria import Cafeteria
from constants import PRIMER_CLIENTE,CIERRE_PUERTA,ESTRELLAS_2,ESTRELLAS_3
from modelo.cliente import ClienteTranquilo,ClienteApurado
from modelo.excepciones import ErrorAccionInvalida
from modelo.enums import EstadoMesa
from modelo.enums import FaseCliente,EstadoPedido,EstadoPartida
import random

LISTA_PROVISIONAL = [ClienteTranquilo]*7 + [ClienteApurado]*3
class MotorJuego:
    def __init__(self, cafeteria, llegada_min = 20, llegada_max = 25, meta = 700, max_perdidos = 6, duracion = 300):
        self._cafeteria = cafeteria
        self._tiempo = 0
        self._llegada_min = llegada_min
        self._llegada_max = llegada_max
        self._proxima_llegada = PRIMER_CLIENTE
        self._perdidos = 0
        self._meta = meta
        self._max_perdidos = max_perdidos
        self._duracion = duracion
        self._estado = EstadoPartida.JUGANDO

    @property
    def tiempo(self):
        return self._tiempo

    @property
    def meta(self):
        return self._meta

    @property
    def duracion(self):
        return self._duracion

    @property
    def max_perdidos(self):
        return self._max_perdidos

    @property
    def estado(self):
        return self._estado

    @property
    def estrellas(self):
        if self.estado != EstadoPartida.VICTORIA:
            return 0
        elif self._cafeteria.caja.dinero >= self._meta and self._cafeteria.caja.dinero < self._meta * ESTRELLAS_2:
            return 1
        elif self._cafeteria.caja.dinero >= self._meta * ESTRELLAS_2 and self._cafeteria.caja.dinero < self._meta * ESTRELLAS_3:
            return 2
        elif self._cafeteria.caja.dinero >= self._meta * ESTRELLAS_3:
            return 3


    @property
    def perdidos(self):
        return self._perdidos

    #Bloque 1

    def tick(self, seg_transcurridos):
        if self._estado != EstadoPartida.JUGANDO:
            return
        
        self._tiempo += seg_transcurridos

        self._gestionar_llegadas()

        self._cafeteria.mesera.actualizar(seg_transcurridos)
        self._cafeteria.cocina.actualizar(seg_transcurridos)

        for mesa in self._cafeteria.mesas:
            if mesa.cliente is not None:
                mesa.cliente.avanzar(seg_transcurridos)

        for cliente in self._cafeteria.fila_puerta:
            cliente.avanzar(seg_transcurridos)

        self._gestionar_abandonos()

        self._retirar_de_fila()

        self._limpiar_descartados()

        self._revisar_fin()
            

    #Bloque 2

    def _gestionar_llegadas(self): #metodo auxiliar
        if self._tiempo >= self._proxima_llegada and self._tiempo < CIERRE_PUERTA:
            clase_cliente = random.choice(LISTA_PROVISIONAL)
            self._cafeteria.fila_puerta.append(clase_cliente())
            self._proxima_llegada = self._tiempo + random.uniform(self._llegada_min,self._llegada_max)

    def sentar_cliente(self,cliente,mesa):
        if cliente not in self._cafeteria.fila_puerta:
            raise ErrorAccionInvalida("El cliente no esta en la fila")

        if cliente.se_fue:
            raise ErrorAccionInvalida("El Cliente ya se fue")

        if mesa.estado != EstadoMesa.LIBRE:
            raise ErrorAccionInvalida("Mesa no disponible")

        self._cafeteria.fila_puerta.remove(cliente)
        mesa.sentar(cliente)
        cliente.siguiente_fase()

    #Bloque 3

    def _buscar_perdido(self):
        for cliente in self._cafeteria.fila_puerta:
            if cliente.se_fue:
                return cliente

        return None

    def _retirar_de_fila(self):
        perdido = self._buscar_perdido()
        while perdido is not None:
            self._cafeteria.fila_puerta.remove(perdido)
            self._perdidos += 1
            perdido = self._buscar_perdido()

    def _gestionar_abandonos(self):
        for mesa in self._cafeteria.mesas:
            if mesa.cliente is not None and mesa.cliente.se_fue:
                self._perdidos += 1
                fase_temp = mesa.cliente.fase
                if fase_temp == FaseCliente.LEYENDO_MENU:
                    mesa.liberar()
                elif fase_temp == FaseCliente.ESPERANDO_CUENTA:
                    mesa.ensuciar()
                elif fase_temp == FaseCliente.ESPERANDO_COMIDA:
                    if mesa.pedido_en_mesa is not None:
                        mesa.pedido_en_mesa.descartar()

                    mesa.liberar()

    def _buscar_descartado(self,lista):
        for pedido in lista:
            if pedido.estado == EstadoPedido.DESCARTADO:
                return pedido

        return None

    def _limpiar_lista(self,lista):
        descartado = self._buscar_descartado(lista)
        while descartado is not None:
            lista.eliminar(descartado)
            descartado = self._buscar_descartado(lista)

    def _limpiar_descartados(self):
        self._limpiar_lista(self._cafeteria.mesera.comandas)
        self._limpiar_lista(self._cafeteria.mesera.bandejas)
        self._cafeteria.mostrador._limpiar_descartados()

    def _revisar_fin(self):
        if self._perdidos >= self._max_perdidos:
            self._estado = EstadoPartida.DERROTA_PERDIDOS
        elif self._tiempo >= self._duracion:
            if self._cafeteria.caja.dinero >= self._meta:
                self._estado = EstadoPartida.VICTORIA
            else:
                self._estado = EstadoPartida.DERROTA_TIEMPO














        


    

