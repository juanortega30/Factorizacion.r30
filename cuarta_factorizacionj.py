# Aplica descuento al precio según el tipo de cliente
def calcular_precio(tipo, precio):
    if tipo == "regular":
        descuento = 0.0
        print("Sin descuento")
        return precio * (1 - descuento)
    elif tipo == "silver":
        descuento = 0.10
        print("Descuento Silver: 10%")
        return precio * (1 - descuento)
    elif tipo == "gold":
        descuento = 0.20
        print("Descuento Gold: 20%")
        return precio * (1 - descuento)
    elif tipo == "platinum":
        descuento = 0.35
        print("Descuento Platinum: 35%")
        return precio * (1 - descuento)
    else:
        print("Tipo desconocido")
        return None

print(calcular_precio("gold", 100))
print(calcular_precio("silver", 200))
print(calcular_precio("vip", 300))






# Factorizada Aplica descuento al precio según el tipo de cliente
DESCUENTOS = {
    "regular":  (0.00, "Sin descuento"),
    "silver":   (0.10, "Descuento Silver: 10%"),
    "gold":     (0.20, "Descuento Gold: 20%"),
    "platinum": (0.35, "Descuento Platinum: 35%"),
}

def calcular_precio(tipo: str, precio: float):
    if tipo not in DESCUENTOS:
        print("Tipo desconocido")
        return None
    descuento, mensaje = DESCUENTOS[tipo]
    print(mensaje)
    return precio * (1 - descuento)

print(calcular_precio("gold", 100))
print(calcular_precio("silver", 200))
print(calcular_precio("vip", 300))