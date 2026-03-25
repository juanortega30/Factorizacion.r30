# Convierte texto a distintos formatos de salida
def convertir(texto, formato):
    if formato == "mayusculas":
        resultado = texto.upper()
        print("Convirtiendo a mayúsculas...")
        return resultado
    elif formato == "minusculas":
        resultado = texto.lower()
        print("Convirtiendo a minúsculas...")
        return resultado
    elif formato == "titulo":
        resultado = texto.title()
        print("Convirtiendo a título...")
        return resultado
    elif formato == "invertido":
        resultado = texto[::-1]
        print("Invirtiendo texto...")
        return resultado
    elif formato == "sin_espacios":
        resultado = texto.replace(" ", "_")
        print("Reemplazando espacios...")
        return resultado
    else:
        print("Formato no soportado")
        return None

print(convertir("hola mundo", "titulo"))
print(convertir("hola mundo", "invertido"))





# factorizado Convierte texto a distintos formatos de salida
CONVERSIONES = {
    "mayusculas":  (lambda t: t.upper(),        "Convirtiendo a mayúsculas..."),
    "minusculas":  (lambda t: t.lower(),        "Convirtiendo a minúsculas..."),
    "titulo":      (lambda t: t.title(),        "Convirtiendo a título..."),
    "invertido":   (lambda t: t[::-1],          "Invirtiendo texto..."),
    "sin_espacios":(lambda t: t.replace(" ","_"),"Reemplazando espacios..."),
}

def convertir(texto: str, formato: str):
    if formato not in CONVERSIONES:
        print("Formato no soportado")
        return None
    funcion, mensaje = CONVERSIONES[formato]
    print(mensaje)
    return funcion(texto)

print(convertir("hola mundo", "titulo"))
print(convertir("hola mundo", "invertido"))