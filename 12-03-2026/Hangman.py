import random

# 1. PREPARACIÓN DE LA MISIÓN
palabras = ["python", "videojuego", "hacker", "teclado", "pantalla"]
palabra_secreta = random.choice(palabras)
letras_adivinadas = []
vidas = 5

print("🚀 ¡Bienvenido a Misión: Salva la Palabra (El Ahorcado)!")

# 2. BUCLE PRINCIPAL DEL JUEGO
while vidas > 0:
    # Mostrar el progreso de la palabra ocultando las letras no adivinadas
    progreso = ""
    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            progreso += letra + " "
        else:
            progreso += "_ "
            
    print(f"\nPalabra actual: {progreso}")
    
    # Verificar si el jugador ya descubrió toda la palabra
    if "_" not in progreso:
        print("🏆 ¡Misión Cumplida! Has adivinado la palabra secreta.")
        break
        
    print(f"❤️ Te quedan {vidas} vidas.")
    
    # 3. ENTRADA DEL JUGADOR
    intento = input("Ingresa una letra: ").lower()
    
    # 4. TOMA DE DECISIONES (Lógica del juego)
    if intento in letras_adivinadas:
        print("⚠️ Ya intentaste con esa letra. ¡Prueba otra!")
    elif intento in palabra_secreta:
        print("✅ ¡Excelente! La letra está en la palabra.")
        letras_adivinadas.append(intento) # Guardamos la letra correcta
    else:
        print("❌ ¡Incorrecto! Pierdes una vida.")
        letras_adivinadas.append(intento) # Guardamos la letra incorrecta
        vidas -= 1

# 5. FIN DEL JUEGO
if vidas == 0:
    print(f"💀 ¡Misión Fallida! Nos quedamos sin vidas. La palabra era: '{palabra_secreta}'")