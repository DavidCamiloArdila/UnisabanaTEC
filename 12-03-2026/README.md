# 📚 Guía de Programas en Python - Para Estudiantes

¡Bienvenido! Este archivo contiene explicaciones detalladas sobre tres programas educativos escritos en Python. Estos programas te ayudarán a aprender conceptos fundamental como **bucles**, **condicionales**, **funciones** y **gráficos**.

---

## 💻 ¡Importante para Usuarios de Windows!

Si usas **Windows**, tienes varias opciones para ejecutar los programas:

**Opción 1: Usar `py` (RECOMENDADO - La más fácil)**
```
py "font game.py"
py Hangman.py
py "Turtle Race.py"
```

**Opción 2: Usar `python` con comillas**
```
python "font game.py"
python Hangman.py
python "Turtle Race.py"
```

**Opción 3: Renombrar archivos sin espacios**
- Renombra: `font game.py` → `font_game.py`
- Renombra: `Turtle Race.py` → `Turtle_Race.py`
- Luego ejecuta: `py font_game.py`

**Otras diferencias en Windows:**
- Algunos atajos de teclado usan **Ctrl** en Windows y **Cmd** en Mac
- Las rutas usan `\` en Windows pero las explicaciones de este documento usan `/` (son equivalentes)

---

## 📁 Archivos en la Carpeta

### 1. 🎮 `font game.py` - Juego de Frontón Espacial (Pong)

#### ¿Qué es?
Un videojuego tipo Pong clásico donde controlas una paleta (paddle) para golpear una pelota y ganar puntos. La pelota rebota en las paredes y debes evitar que caiga por la parte inferior.

#### ¿Cómo se usa?
1. Abre una terminal en la carpeta
2. Ejecuta uno de estos comandos según tu sistema:
   - **Mac/Linux:** `python3 font\ game.py`
   - **Windows:** `python "font game.py"` o `python font game.py`
3. Usa las teclas **←** (izquierda) y **→** (derecha) para mover la paleta
4. Golpea la pelota amarilla para ganar puntos
5. Si la pelota cae por abajo, ¡GAME OVER!

#### 📖 Conceptos que Aprenderás

**Variables:** Se usan para guardar información como:
```python
puntuacion = 0  # Guardamos los puntos
```

**Objetos Turtle:** Son "tortugas" que podemos dibujar en pantalla:
```python
jugador = turtle.Turtle()        # Creamos la paleta
jugador.shape("square")          # Le damos forma cuadrada
jugador.color("cyan")            # La pintamos de color cyan
jugador.goto(0, -250)            # La colocamos en posición
```

**Funciones:** Son bloques de código que hacen tareas específicas:
```python
def mover_izquierda():           # Definimos la función
    x = jugador.xcor()           # Obtenemos posición X
    if x > -240:                 # Comprobamos limite
        jugador.setx(x - 40)     # Movemos a la izquierda
```

**Bucle Principal (while):** Repite el código constantemente:
```python
while True:  # Repetir para siempre
    pelota.setx(pelota.xcor() + pelota.dx)  # Mover la pelota
    # ... más código
```

**Colisiones:** Verificamos si dos objetos se tocan:
```python
if (pelota.ycor() < -235 and pelota.ycor() > -245) and \
   (pelota.xcor() < jugador.xcor() + 55 and pelota.xcor() > jugador.xcor() - 55):
    pelota.dy *= -1  # Invertimos dirección
    puntuacion += 1  # Sumamos punto
```

---

### 2. 🎯 `Hangman.py` - Misión: Salva la Palabra (El Ahorcado)

#### ¿Qué es?
Un juego de adivinanzas por consola donde debes adivinar una palabra letra por letra. Tienes 5 intentos fallidos antes de perder.

#### ¿Cómo se usa?
1. Abre una terminal en la carpeta
2. Ejecuta uno de estos comandos según tu sistema:
   - **Mac/Linux:** `python3 Hangman.py`
   - **Windows:** `python Hangman.py`
3. Se te mostrará una palabra oculta con guiones: `_ _ _ _ _`
4. Escribe letras una por una
5. Si la letra está en la palabra, ¡ganaste esa letra!
6. Si no está, pierdes una vida
7. Cuando completes la palabra, ¡ganaste! 🏆

#### 📖 Conceptos que Aprenderás

**Listas:** Colecciones de datos:
```python
palabras = ["python", "videojuego", "hacker", "teclado", "pantalla"]
letras_adivinadas = []  # Lista vacía que llenaremos
```

**random.choice():** Selecciona un elemento aleatorio:
```python
palabra_secreta = random.choice(palabras)  # Elige una palabra al azar
```

**Bucle for:** Repite código para cada elemento:
```python
for letra in palabra_secreta:  # Para cada letra de la palabra
    if letra in letras_adivinadas:  # Si ya adivinamos esa letra
        progreso += letra + " "     # Mostrar la letra
    else:
        progreso += "_ "            # Mostrar guion
```

**Condicionales (if/elif/else):** Toman decisiones:
```python
if intento in letras_adivinadas:          # ¿Ya intentaste?
    print("Ya intentaste con esa letra")
elif intento in palabra_secreta:          # ¿Está en la palabra?
    print("¡Excelente!")
    letras_adivinadas.append(intento)
else:                                      # Si no está
    print("¡Incorrecto!")
    vidas -= 1  # Resta una vida
```

**Entrada del usuario (input):** Pedir datos al jugador:
```python
intento = input("Ingresa una letra: ").lower()  # `.lower()` convierte a minúsculas
```

---

### 3 🐢 `Turtle Race.py` - La Gran Carrera de Tortugas

#### ¿Qué es?
Un programa visual donde dos tortugas (verde y naranja) corren hacia la meta. ¡La velocidad de cada una es aleatoria, así que nunca sabes quién ganará!

#### ¿Cómo se usa?
1. Abre una terminal en la carpeta
2. Ejecuta uno de estos comandos según tu sistema:
   - **Mac/Linux:** `python3 Turtle\ Race.py`
   - **Windows:** `python "Turtle Race.py"` o `python Turtle Race.py`
3. Verás una ventana con dos tortugas en la línea de salida
4. Las tortugas comienzan a moverse aleatoriamente
5. La primera en llegar a la meta gana 🏆
6. El ganador se anuncia en la ventana

#### 📖 Conceptos que Aprenderás

**Módulos (import):** Traen código adicional:
```python
import turtle      # Para gráficos
import random      # Para números aleatorios
import time        # Para pausas de tiempo
```

**random.randint():** Genera números aleatorios:
```python
avance_t1 = random.randint(5, 15)  # Número entre 5 y 15 (incluidos)
```

**Objetos múltiples:** Crear varios objetos similares:
```python
t1 = turtle.Turtle()  # Primera tortuga
t1.color("green")
t1.goto(-200, 50)

t2 = turtle.Turtle()  # Segunda tortuga
t2.color("orange")
t2.goto(-200, -50)
```

**loop while con condiciones complejas:**
```python
while t1.xcor() < meta and t2.xcor() < meta:  # Mientras ninguna llegue a meta
    t1.forward(random.randint(5, 15))         # Avance aleatorio
    t2.forward(random.randint(5, 15))
    time.sleep(0.05)  # Pausa para ver el movimiento
```

**Comparaciones (if/elif):**
```python
if t1.xcor() >= meta:      # ¿Tortuga 1 llegó primero?
    print("¡VERDE ganó!")
elif t2.xcor() >= meta:    # ¿Tortuga 2 llegó primero?
    print("¡NARANJA ganó!")
```

---

## 🐍 Cómo Usar la Consola de Depuración (Debug Console)

La consola de depuración te ayuda a encontrar errores y entender qué está pasando en tu código.

### Opción 1: Usar print() para ver valores

Es la forma más simple de depurar:

```python
nombre = "Juan"
edad = 15
print(f"El estudiante {nombre} tiene {edad} años")  # Verás el resultado en consola
```

### Opción 2: Usar el Debugger de VS Code

#### Paso 1: Instalar extensión Python
- Abre VS Code
- Ve a **Extensions** (Ctrl+Shift+X en Windows/Linux, Cmd+Shift+X en Mac)
- Busca "Python" y instala la oficial por Microsoft

#### Paso 2: Crear un punto de quiebre (Breakpoint)
- Abre tu archivo `.py`
- Haz clic en el número de línea donde quieras parar la ejecución
- Verás un punto rojo

#### Paso 3: Ejecutar con Debug
- Presiona **F5** o ve a **Run → Start Debugging**
- Selecciona "Python" si te lo pide
- El programa se detendrá en el breakpoint

#### Paso 4: Inspeccionar variables
En la consola de depuración que sale, puedes ver:
- **Variables locales:** Los valores de tus variables
- **Watch:** Añade variables específicas para observar
- **Call Stack:** Dónde estás en tu código

#### Ejemplo de Debugging en Hangman.py:

```python
# Quieres saber si la palabra se eligió correctamente
# Añade un breakpoint aquí:
palabra_secreta = random.choice(palabras)
print(f"DEBUG: La palabra secreta es '{palabra_secreta}'")  # Verás en console

# Dentro del loop, quieres ver qué letras adivinaste:
print(f"DEBUG: Letras adivinadas: {letras_adivinadas}")
print(f"DEBUG: Vidas restantes: {vidas}")
```

### Opción 3: Depuración en programas Turtle

Para ver qué pasa en tus variables durante un juego:

```python
# En font game.py:
while True:
    ventana.update()
    # ... código del juego ...
    
    # Si algo no funciona, añade debugging:
    print(f"Posición de pelota: X={pelota.xcor()}, Y={pelota.ycor()}")
    print(f"Posición de jugador: X={jugador.xcor()}")
```

---

## 🎯 Consejos para Aprender Mejor

1. **Experimenta:** Cambia los números (velocidades, colores, tamaños) y observa qué sucede
   ```python
   # En Turtle Race, cambia esto:
   avance_t1 = random.randint(5, 15)
   # A esto para carreras más lentas:
   avance_t1 = random.randint(1, 5)
   ```

2. **Agrrega print() a menudo:** Es tu mejor amigo para entender el código
   ```python
   print(f"Variable importante: {mi_var}")
   ```

3. **Lee los mensajes de error:** Te dicen exactamente dónde está el problema

4. **Comenta tu código:** Usa `#` para explicar qué hace cada línea

5. **Juega con el código:** Cambia colores, palabras, velocidades y observa

---

## 📞 Errores Comunes y Soluciones

| Error | Causa | Solución |
|-------|-------|----------|
| `ModuleNotFoundError: No module named 'turtle'` | Turtle no está instalado | Instala con: `pip install turtle` |
| `IndentationError` | El código no tiene indentación correcta | Revisa los espacios al inicio de las líneas |
| `NameError: name 'x' is not defined` | Usaste una variable que no existe | Define la variable antes de usarla |
| El juego se cierra inmediatamente | Falta algo en el código | Revisa que el programa sea completo |

---

## 🚀 ¡Próximos Pasos!

Ahora que entiendes estos programas, puedes:
1. Modificar los colores y formas
2. Cambiar las palabras en Hangman
3. Añadir más tortugas en la carrera
4. Combinar conceptos para crear nuevos juegos
5. Aprender sobre clases para organizar mejor tu código

¡Feliz aprendizaje! 🎓

---

**Creado para estudiantes de Unisabana TEC**
*Recuerda: El mejor código es el que tú entiendes completamente.*
