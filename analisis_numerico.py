# Título: Análisis Numérico y Par/Impar

def analizar_numero(numero_str):
    """Determina si un número es positivo, negativo o cero, y si es par o impar."""
    try:
        numero = int(numero_str)
    except ValueError:
        print("Error: Ingresa un número entero válido.")
        return

    if numero > 0:
        print(f"El número {numero} es Positivo.")
    elif numero < 0:
        print(f"El número {numero} es Negativo.")
    else:
        print(f"El número {numero} es Cero.")
        return 

    if numero % 2 == 0:
        print(f"El número {numero} es Par.")
    else:
        print(f"El número {numero} es Impar.")


if __name__ == "__main__":
    print("--- Analizador de Números ---")
    num_input = input("Ingresa un número entero: ")
    analizar_numero(num_input)