def saludar(nombre_completo):
    # Validación sugerida por el revisor
    if not nombre_completo.strip():
        return "Error: El nombre no puede estar vacío."
    return f"Hola {nombre_completo}"

print(saludar("Esteban Oliver Arroba Condori"))