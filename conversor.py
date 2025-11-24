# Título: Conversor de Unidades (Celsius a Fahrenheit)

def celsius_a_fahrenheit(celsius_str):
    """Convierte una temperatura de Celsius a Fahrenheit."""
    try:
        celsius_float = float(celsius_str)  
        fahrenheit_float = (celsius_float * 9/5) + 32
        
        return fahrenheit_float
    except ValueError:
        return None

if __name__ == "__main__":
    print("--- Conversor de Temperatura ---")
    
    temp_celsius = input("Ingresa la temperatura en Celsius: ")
    
    resultado = celsius_a_fahrenheit(temp_celsius)
    
    if resultado is not None:
        mensaje_salida = f"{temp_celsius}°C son equivalentes a {resultado:.2f}°F."
        print(mensaje_salida)
    else:
        print("Error: Entrada no válida. Por favor, ingresa un número.")