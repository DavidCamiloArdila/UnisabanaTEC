import turtle
import random
import time

# 1. PREPARAR EL ESCENARIO
pantalla = turtle.Screen()
pantalla.title("¡La Gran Carrera de Tortugas!")
pantalla.bgcolor("lightblue")
pantalla.setup(width=600, height=400) # Tamaño fijo para que en Mac se vea mejor

# --- EXTRA: DIBUJAR LA LÍNEA DE META ---
meta_linea = turtle.Turtle()
meta_linea.penup()
meta_linea.goto(200, 100)
meta_linea.pendown()
meta_linea.right(90)
meta_linea.forward(200)
meta_linea.hideturtle() # Escondemos la flecha para que solo se vea la línea

# 2. CREAR LOS JUGADORES
# Tortuga 1 - Verde
t1 = turtle.Turtle()
t1.shape("turtle")
t1.color("green")
t1.speed(3) # Ajustamos velocidad de animación
t1.penup() 
t1.goto(-200, 50)

# Tortuga 2 - Naranja
t2 = turtle.Turtle()
t2.shape("turtle")
t2.color("orange")
t2.speed(3) # Ajustamos velocidad de animación
t2.penup()
t2.goto(-200, -50)

# 3. LÓGICA DE LA CARRERA
meta = 200

# Pequeña cuenta atrás para que te dé tiempo a ver la ventana
print("¡Preparados, listos...!")
time.sleep(1) 

while t1.xcor() < meta and t2.xcor() < meta:
    # Generar avance aleatorio
    avance_t1 = random.randint(5, 15) 
    avance_t2 = random.randint(5, 15)
    
    t1.forward(avance_t1)
    t2.forward(avance_t2)
    
    # Pausa de 0.05 segundos para que el ojo humano siga el movimiento
    time.sleep(0.05)

# 4. DECIDIR AL GANADOR
if t1.xcor() >= meta:
    ganador = "VERDE"
    print(f"🏆 ¡La tortuga {ganador} ha ganado la carrera!")
elif t2.xcor() >= meta:
    ganador = "NARANJA"
    print(f"🏆 ¡La tortuga {ganador} ha ganado la carrera!")

# Escribir el ganador en la pantalla de Turtle
anunciador = turtle.Turtle()
anunciador.hideturtle()
anunciador.penup()
anunciador.goto(0, 0)
anunciador.write(f"¡GANÓ LA {ganador}!", align="center", font=("Arial", 16, "bold"))

# Mantener la ventana abierta
pantalla.exitonclick()