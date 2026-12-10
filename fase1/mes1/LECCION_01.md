# Lección 1: tu primer programa en Python

**Fase 1 · Mes 1** · Tiempo estimado: 2 bloques de 90 minutos

## Objetivo
Crear una calculadora de interés compuesto y entender cada línea.

---

## Parte A: Instalar las herramientas (solo una vez)

### 1. Instalar Python
1. Entra en **python.org/downloads** y descarga la última versión.
2. **Windows:** al instalar, marca la casilla **"Add Python to PATH"** (abajo, en la primera pantalla). Es el error más común si se olvida.
3. Comprueba la instalación: abre la terminal (en Windows, busca "cmd" o "PowerShell") y escribe:
   ```
   python --version
   ```
   Debe aparecer algo como `Python 3.13.x`. En Mac o Linux, usa `python3 --version`.

### 2. Instalar VS Code (el editor donde escribirás el código)
1. Descárgalo de **code.visualstudio.com**.
2. Ábrelo, ve a Extensiones (el icono de los 4 cuadrados) e instala la extensión **"Python"** de Microsoft.
3. Opcional: instala el paquete de idioma **"Spanish Language Pack"**.

### 3. Descargar este proyecto
Descarga el archivo `fase1/mes1/01_interes_compuesto.py` de tu repositorio en GitHub, o créalo y copia el código a mano. **Copiarlo a mano es mejor para aprender.**

---

## Parte B: Ejecutar el programa
En la terminal, dentro de la carpeta del archivo:
```
python 01_interes_compuesto.py
```
Responde las preguntas. Por ejemplo, con 1000 USD al 8% durante 10 años, el resultado debe ser **$2,158.92**.

---

## Parte C: Los 6 conceptos de hoy

| Concepto | Qué es | Ejemplo |
|---|---|---|
| **Comentario** | Texto que Python ignora, para humanos | `# esto es un comentario` |
| **print()** | Muestra algo en pantalla | `print("Hola")` |
| **Variable** | Caja con nombre que guarda un valor | `tasa = 0.08` |
| **input()** | Pide un dato al usuario (siempre llega como texto) | `nombre = input("¿Nombre? ")` |
| **float() / int()** | Convierte texto en número decimal o entero | `float("8.5")` da `8.5` |
| **Operadores** | `+` suma, `-` resta, `*` multiplica, `/` divide, `**` potencia | `2 ** 3` da `8` |

---

## Parte D: Práctica de recuperación (¡no te la saltes!)

Hazla **sin mirar el código ni esta guía**. Escribe las respuestas en papel y después comprueba.

1. ¿Por qué hay que usar `float()` alrededor de `input()`?
2. ¿Qué hace `**` en Python?
3. ¿Por qué dividimos la tasa entre 100?
4. Escribe de memoria la fórmula del interés compuesto.
5. ¿Qué pasaría si quitas `float()` y ejecutas el programa? (Pruébalo después y lee el error.)

---

## Parte E: Retos (de menor a mayor dificultad)

1. **Fácil:** cambia el título del programa por uno tuyo.
2. **Fácil:** añade una línea que muestre cuántas veces se multiplicó tu dinero (pista: `capital_final / capital_inicial`).
3. **Medio:** pide también la **inflación anual** y calcula el capital final en "dinero de hoy":
   `capital_real = capital_final / (1 + inflacion) ** anios`
4. **Difícil:** compara dos escenarios en el mismo programa: 5% contra 10% anual durante 30 años. ¿Te sorprende la diferencia? Eso es el poder del interés compuesto.

Cuando termines los retos, pégame tu código y te lo reviso.

---

## Errores comunes
- `SyntaxError`: falta una comilla, un paréntesis o dos puntos `:`.
- `ValueError: could not convert string to float`: escribiste letras o usaste coma decimal (`8,5`). En Python el decimal se escribe con **punto**: `8.5`.
- `IndentationError`: la sangría (los espacios al inicio de línea) no está bien alineada. Python la usa para saber qué líneas van dentro del `for`.
