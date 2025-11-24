# Título: Sistema de Agenda de Contactos (uso de Diccionario)

agenda = {
    "Raul": {"telefono": "+56912345678", "email": "raul@ejemplo.com"},
    "Ana": {"telefono": "+56987654321", "email": "ana@ejemplo.com"},
}

def mostrar_contactos():
    """Imprime todos los contactos almacenados en la agenda."""
    print("\n--- Lista de Contactos ---")
    if not agenda:
        print("La agenda está vacía.")
        return
        
    for nombre, datos in agenda.items():
        print(f"Nombre: {nombre}")
        print(f"  Teléfono: {datos['telefono']}")
        print(f"  Email: {datos['email']}")
        print("--------------------------")

def agregar_contacto(nombre, telefono, email):
    """Agrega un nuevo contacto al diccionario."""
    # Validación simple de datos
    if nombre in agenda:
        print(f"Error: El contacto {nombre} ya existe.")
    elif not nombre or not telefono:
        print("Error: Nombre y teléfono son obligatorios.")
    else:
        # Uso de diccionario para almacenar datos
        agenda[nombre] = {"telefono": telefono, "email": email}
        print(f"Contacto {nombre} agregado con éxito.")

if __name__ == "__main__":
    mostrar_contactos()
    
    print("\n--- Agregar un nuevo contacto ---")
    nombre_nuevo = input("Nombre del nuevo contacto: ")
    tel_nuevo = input("Teléfono: ")
    email_nuevo = input("Email: ")
    
    agregar_contacto(nombre_nuevo, tel_nuevo, email_nuevo)
    
    mostrar_contactos()