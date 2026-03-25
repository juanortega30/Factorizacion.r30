# El uso de múltiples condicionales if-elif para elegir un comportamiento hace que la función crezca indefinidamente cada vez que se añade una nueva opción.
def procesar_notificacion(tipo_notificacion, usuario, mensaje):
    if tipo_notificacion == 'email':
        direccion = usuario.get('email')
        if direccion:
            print("Conectando al servidor SMTP...")
            print(f"Enviando email a {direccion}: {mensaje}")
            return True
        return False
    elif tipo_notificacion == 'sms':
        telefono = usuario.get('telefono')
        if telefono:
            print("Conectando a la API de Twilio...")
            print(f"Enviando SMS a {telefono}: {mensaje}")
            return True
        return False
    elif tipo_notificacion == 'push':
        device_token = usuario.get('device_token')
        if device_token:
            print("Conectando a Firebase Cloud Messaging...")
            print(f"Enviando Push al dispositivo {device_token}: {mensaje}")
            return True
        return False
    else:
        print("Tipo de notificación no soportado")
        return False
    




# Refactorizado Se utiliza un diccionario como mapa de estrategias para invocar la función correspondiente, eliminando por completo la cadena de condicionales.

def enviar_email(usuario, mensaje):
    if direccion := usuario.get('email'):
        print(f"Conectando al servidor SMTP...\nEnviando email a {direccion}: {mensaje}")
        return True
    return False

def enviar_sms(usuario, mensaje):
    if telefono := usuario.get('telefono'):
        print(f"Conectando a Twilio...\nEnviando SMS a {telefono}: {mensaje}")
        return True
    return False

def enviar_push(usuario, mensaje):
    if token := usuario.get('device_token'):
        print(f"Conectando a Firebase...\nEnviando Push al dispositivo {token}: {mensaje}")
        return True
    return False

def procesar_notificacion(tipo_notificacion, usuario, mensaje):
    estrategias = {
        'email': enviar_email,
        'sms': enviar_sms,
        'push': enviar_push
    }
    
    manejador = estrategias.get(tipo_notificacion)
    if not manejador:
        print("Tipo de notificación no soportado")
        return False
        
    return manejador(usuario, mensaje)