# ============================================================
#  ReactorarK - Fase 1, Mes 1, Lección 1
#  Calculadora de interés compuesto
# ============================================================
#
#  Las líneas que empiezan con "#" son COMENTARIOS.
#  Python las ignora: sirven para que los humanos entendamos el código.
#
#  Fórmula del interés compuesto:
#
#       capital_final = capital_inicial * (1 + tasa) ** años
#
#  En Python:
#    *   significa multiplicar
#    **  significa "elevado a" (potencia)
# ============================================================


# ------------------------------------------------------------
# PASO 1: Mostrar un título en pantalla
# ------------------------------------------------------------
# print() muestra texto en la pantalla.
# El texto va entre comillas: a eso se le llama "string" (cadena de texto).
print("=== Calculadora de interés compuesto ===")
print()  # print() vacío deja una línea en blanco


# ------------------------------------------------------------
# PASO 2: Pedir datos al usuario
# ------------------------------------------------------------
# input() muestra una pregunta y espera a que el usuario escriba algo.
# Lo que escribe el usuario SIEMPRE llega como texto.
#
# float() convierte ese texto en un número con decimales.
# Sin float(), Python no podría hacer cálculos con él.
#
# Guardamos cada respuesta en una VARIABLE: una "caja con nombre"
# donde se guarda un valor para usarlo después.

capital_inicial = float(input("¿Cuánto dinero inviertes al inicio? (USD): "))
tasa_anual = float(input("¿Qué rentabilidad anual esperas? (en %, ej. 8): "))
anios = int(input("¿Durante cuántos años? "))
# int() convierte el texto en un número ENTERO (sin decimales).
# Usamos "anios" en vez de "años" para evitar la letra ñ en nombres de variables.


# ------------------------------------------------------------
# PASO 3: Hacer el cálculo
# ------------------------------------------------------------
# El usuario escribe 8 (por ciento), pero la fórmula necesita 0.08.
# Por eso dividimos entre 100.
tasa_decimal = tasa_anual / 100

capital_final = capital_inicial * (1 + tasa_decimal) ** anios
ganancia = capital_final - capital_inicial


# ------------------------------------------------------------
# PASO 4: Mostrar el resultado
# ------------------------------------------------------------
# Una "f-string" (texto con f delante) permite meter variables dentro
# del texto usando llaves { }.
# ":,.2f" significa: separador de miles y 2 decimales.
print()
print("=== Resultado ===")
print(f"Capital inicial:  ${capital_inicial:,.2f}")
print(f"Rentabilidad:     {tasa_anual}% anual")
print(f"Plazo:            {anios} años")
print(f"Capital final:    ${capital_final:,.2f}")
print(f"Ganancia total:   ${ganancia:,.2f}")
print()


# ------------------------------------------------------------
# PASO 5 (bonus): Ver el crecimiento año por año
# ------------------------------------------------------------
# Esto usa un BUCLE "for", que verás a fondo en el Mes 2.
# Por ahora quédate con la idea: repite las líneas con sangría
# una vez por cada año, de 1 hasta "anios".
print("=== Crecimiento año por año ===")
for anio in range(1, anios + 1):
    capital_en_ese_anio = capital_inicial * (1 + tasa_decimal) ** anio
    print(f"Año {anio:>2}: ${capital_en_ese_anio:,.2f}")
