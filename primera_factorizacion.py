# Función monolítica que mezcla cálculos aritméticos, lógica de negocio y presentación de formato de texto en un solo bloque complejo.
def procesar_orden_compra(orden):
    if not orden.get('items'):
        raise ValueError("La orden no tiene items")
    
    total = 0
    for item in orden['items']:
        total += item['precio'] * item['cantidad']
        
    descuento = 0
    if orden.get('cupon') == 'VERANO20':
        descuento = total * 0.20
    elif orden.get('cupon') == 'BIENVENIDA':
        descuento = total * 0.10
        
    total_con_descuento = total - descuento
    impuestos = total_con_descuento * 0.19
    total_final = total_con_descuento + impuestos
    
    recibo = "--- RECIBO ---\n"
    for item in orden['items']:
        recibo += f"{item['nombre']}: {item['precio']} x {item['cantidad']}\n"
    recibo += f"Subtotal: {total}\n"
    recibo += f"Descuento: {descuento}\n"
    recibo += f"Impuestos: {impuestos}\n"
    recibo += f"Total Final: {total_final}\n"
    
    return recibo






# Factorizado Se delegan responsabilidades a funciones más pequeñas y específicas, aislando la lógica matemática de la generación de texto.
def calcular_total(items):
    return sum(item['precio'] * item['cantidad'] for item in items)

def calcular_descuento(total, cupon):
    descuentos = {'VERANO20': 0.20, 'BIENVENIDA': 0.10}
    return total * descuentos.get(cupon, 0)

def generar_recibo_texto(orden, subtotal, descuento, impuestos, total_final):
    lineas = ["--- RECIBO ---"]
    lineas.extend([f"{i['nombre']}: {i['precio']} x {i['cantidad']}" for i in orden['items']])
    lineas.extend([
        f"Subtotal: {subtotal}",
        f"Descuento: {descuento}",
        f"Impuestos: {impuestos}",
        f"Total Final: {total_final}"
    ])
    return "\n".join(lineas) + "\n"

def procesar_orden_compra(orden):
    if not orden.get('items'):
        raise ValueError("La orden no tiene items")
        
    subtotal = calcular_total(orden['items'])
    descuento = calcular_descuento(subtotal, orden.get('cupon'))
    total_con_descuento = subtotal - descuento
    impuestos = total_con_descuento * 0.19
    total_final = total_con_descuento + impuestos
    
    return generar_recibo_texto(orden, subtotal, descuento, impuestos, total_final)