from modelo.cafeteria import Cafeteria
from modelo.cliente import ClienteApurado
from modelo.enums import EstadoPartida
from motor.juego_motor import MotorJuego

# 1. Derrota por tiempo
cafe = Cafeteria(4)
motor = MotorJuego(cafe, meta=700, duracion=10)
for _ in range(101):
    motor.tick(0.1)
print(motor.estado)                 # esperado: EstadoPartida.DERROTA_TIEMPO
print(motor.estrellas)              # esperado: 0

# 2. Derrota por perdidos (con la meta ya superada)
cafe = Cafeteria(4)
motor = MotorJuego(cafe, meta=100, max_perdidos=1)
cafe.caja.ingresar(500)
c = ClienteApurado()
c.avanzar(100)
cafe.fila_puerta.append(c)
motor.tick(0.1)
print(motor.estado)                 # esperado: EstadoPartida.DERROTA_PERDIDOS

# 3. Victoria con 2 estrellas
cafe = Cafeteria(4)
motor = MotorJuego(cafe, meta=100, duracion=10)
cafe.caja.ingresar(130)
for _ in range(101):
    motor.tick(0.1)
print(motor.estado)                 # esperado: EstadoPartida.VICTORIA
print(motor.estrellas)              # esperado: 2

# 4. Después del fin, el reloj no avanza
t = motor.tiempo
motor.tick(5)
print(motor.tiempo == t)            # esperado: True

# 5. Un cliente sentado que se va se detecta durante el tick
cafe = Cafeteria(4)
motor = MotorJuego(cafe)
c = ClienteApurado()
cafe.mesas[0].sentar(c)
c.siguiente_fase()                  # LEYENDO_MENU, 5 s de paciencia
for _ in range(60):
    motor.tick(0.1)                 # 6 s
print(cafe.mesas[0].estado)         # esperado: EstadoMesa.LIBRE
print(motor.perdidos)               # esperado: 1