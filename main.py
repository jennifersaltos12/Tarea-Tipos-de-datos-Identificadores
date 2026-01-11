"""
Programa: Calculadora de Índice de Masa Corporal (IMC)
Funcionalidad: Solicita datos del usuario para calcular su estado de salud físico
basado en su peso y altura, demostrando el uso de diversos tipos de datos.
"""


def calcular_indice_masa_corporal():
    # --- Entrada de datos (Strings y Conversión) ---
    print("--- BIENVENIDO AL REGISTRO DE SALUD ---")

    # Identificadores en snake_case
    nombre_usuario = input("Ingrese su nombre: ")  # Tipo: String
    peso_kg = float(input("Ingrese su peso en kg (ej. 70.5): "))  # Tipo: Float
    altura_m = float(input("Ingrese su altura en metros (ej. 1.75): "))  # Tipo: Float
    edad_usuario = int(input("Ingrese su edad: "))  # Tipo: Integer

    # --- Lógica de cálculo ---
    # La fórmula es peso / altura al cuadrado
    valor_imc = peso_kg / (altura_m ** 2)

    # Determinar si tiene un peso saludable (Tipo: Boolean)
    es_saludable = 18.5 <= valor_imc <= 24.9

    # --- Salida de resultados ---
    print("\n--- RESUMEN DE REGISTRO ---")
    print(f"Usuario: {nombre_usuario}")
    print(f"Edad: {edad_usuario} años")
    print(f"Su IMC calculado es: {valor_imc:.2f}")

    if es_saludable:
        print("Estado: Usted tiene un peso saludable. (Resultado: " + str(es_saludable) + ")")
    else:
        print("Estado: Su peso está fuera del rango normal. (Resultado: " + str(es_saludable) + ")")


# Ejecución del programa
if __name__ == "__main__":
    calcular_indice_masa_corporal()
