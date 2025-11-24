# Título: Calculadora de Áreas con Funciones

def calcular_area_circulo(radio):
    """Calcula el área de un círculo dado su radio."""
    PI = 3.14159
    if radio < 0:
        return "Error: El radio no puede ser negativo."
    # Uso de la función pow (potencia)
    area = PI * pow(radio, 2) 
    return area

def calcular_area_rectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    if base <= 0 or altura <= 0:
        return "Error: Base y altura deben ser positivas."
    area = base * altura
    return area

if __name__ == "__main__":
    print("--- Calculadora de Áreas ---")
    
    radio_input = float(input("Ingresa el radio del círculo: "))
    area_c = calcular_area_circulo(radio_input)
    print(f"Área del círculo con radio {radio_input}: {area_c:.2f}")

    base_input = float(input("Ingresa la base del rectángulo: "))
    altura_input = float(input("Ingresa la altura del rectángulo: "))
    area_r = calcular_area_rectangulo(base_input, altura_input)
    print(f"Área del rectángulo: {area_r:.2f}")