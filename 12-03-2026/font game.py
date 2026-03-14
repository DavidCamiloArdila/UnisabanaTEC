import turtle
import time

# --- 1. CONFIGURACIÓN DEL ESCENARIO ---
ventana = turtle.Screen()
ventana.title("Frontón Espacial")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0)

# --- 2. VARIABLES DE JUEGO ---
puntuacion = 0

# --- 3. CREACIÓN DEL JUGADOR (La Paleta) ---
jugador = turtle.Turtle()
jugador.shape("square")
jugador.color("cyan")
jugador.shapesize(stretch_wid=1, stretch_len=5)
jugador.penup()
jugador.goto(0, -250)

# --- 4. CREACIÓN DE LA PELOTA ---
pelota = turtle.Turtle()
pelota.shape("circle")
pelota.color("yellow")
pelota.penup()
pelota.goto(0, 0)
pelota.dx = 4 
pelota.dy = -4

# --- 5. MARCADOR DE PUNTOS ---
texto = turtle.Turtle()
texto.speed(0)
texto.color("white")
texto.penup()
texto.hideturtle()
texto.goto(0, 260)
texto.write("Puntos: 0", align="center", font=("Courier", 24, "normal"))

# --- 6. NUEVO: OBJETO PARA MENSAJES DE ALERTA ---
# Este objeto estará oculto y solo escribirá cuando perdamos
alerta = turtle.Turtle()
alerta.speed(0)
alerta.color("red")
alerta.penup()
alerta.hideturtle()
alerta.goto(0, 0) # Lo centramos en la pantalla

# --- 7. FUNCIONES DE MOVIMIENTO ---
def mover_izquierda():
    x = jugador.xcor()
    if x > -240:
        jugador.setx(x - 40)

def mover_derecha():
    x = jugador.xcor()
    if x < 240:
        jugador.setx(x + 40)

ventana.listen()
ventana.onkeypress(mover_izquierda, "Left")
ventana.onkeypress(mover_derecha, "Right")

# --- 8. BUCLE PRINCIPAL ---
while True:
    ventana.update() 
    time.sleep(0.01)

    # Movimiento de la pelota
    pelota.setx(pelota.xcor() + pelota.dx)
    pelota.sety(pelota.ycor() + pelota.dy)

    # Rebotes laterales
    if pelota.xcor() > 290 or pelota.xcor() < -290:
        pelota.dx *= -1

    # Rebote techo
    if pelota.ycor() > 290:
        pelota.dy *= -1

    # Colisión con paleta
    if (pelota.ycor() < -235 and pelota.ycor() > -245) and (pelota.xcor() < jugador.xcor() + 55 and pelota.xcor() > jugador.xcor() - 55):
        pelota.sety(-235)
        pelota.dy *= -1
        puntuacion += 1
        texto.clear()
        texto.write(f"Puntos: {puntuacion}", align="center", font=("Courier", 24, "normal"))

    # --- LÓGICA DE PERDER ---
    if pelota.ycor() < -290:
        # 1. Mostrar mensaje en pantalla
        alerta.write("¡GAME OVER!", align="center", font=("Arial", 40, "bold"))
        ventana.update() # Forzamos la actualización para que se vea el texto
        
        # 2. Pausa para que el jugador vea que perdió
        time.sleep(2)
        
        # 3. Limpiar el mensaje y reiniciar
        alerta.clear()
        pelota.goto(0, 0)
        pelota.dy *= -1
        puntuacion = 0
        texto.clear()
        texto.write("Puntos: 0", align="center", font=("Courier", 24, "normal"))