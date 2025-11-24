# Título: Generador de Tablas de Multiplicar y Factorial

def generar_tabla(base):
    """Muestra la tabla de multiplicar de un número base del 1 al 10."""
    print(f"\n--- Tabla de Multiplicar del {base} ---")
    for i in range(1, 11):
        resultado = base * i
        print(f"{base} x {i:2} = {resultado}")

def calcular_factorial(n):
    """Calcula el factorial de un número n."""
    if n < 0:
        return "Error: Factorial no definido para números negativos."
    if n == 0:
        return 1
    
    factorial = 1
    contador = n
    while contador > 1:
        factorial *= contador
        contador -= 1
    return factorial

if __name__ == "__main__":
    try:
        num_tabla = int(input("Ingresa el número para la tabla de multiplicar: "))
        generar_tabla(num_tabla)

        num_factorial = int(input("\nIngresa un número para calcular su factorial: "))
        print(f"El factorial de {num_factorial} es: {calcular_factorial(num_factorial)}")

    except ValueError:
        print("Error: Ingresa solo números enteros.")