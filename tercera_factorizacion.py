# La inicialización manual de una clase requiere escribir mucho código repetitivo para declarar variables de instancia y hacer validaciones básicas.
class PerfilUsuario:
    def __init__(self, nombre, edad, correo, rol="usuario_estandar", activo=True):
        if not isinstance(nombre, str) or not nombre:
            raise ValueError("Nombre inválido")
        if not isinstance(edad, int) or edad < 0:
            raise ValueError("Edad inválida")
        if not isinstance(correo, str) or "@" not in correo:
            raise ValueError("Correo inválido")
        
        self.nombre = nombre
        self.edad = edad
        self.correo = correo
        self.rol = rol
        self.activo = activo
        self.fecha_creacion = "2023-10-25" 
        self.ultimo_acceso = None

    def desactivar_perfil(self):
        self.activo = False
        self.ultimo_acceso = "2023-10-26"

    def hacer_administrador(self):
        self.rol = "administrador"





# Factorizado El uso del decorador 'dataclass' genera el constructor automáticamente, y el método mágico '__post_init__' permite aislar las validaciones limpiamente.
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class PerfilUsuario:
    nombre: str
    edad: int
    correo: str
    rol: str = "usuario_estandar"
    activo: bool = True
    fecha_creacion: str = field(default_factory=lambda: "2023-10-25")
    ultimo_acceso: Optional[str] = None

    def __post_init__(self):
        if not self.nombre:
            raise ValueError("Nombre inválido")
        if self.edad < 0:
            raise ValueError("Edad inválida")
        if "@" not in self.correo:
            raise ValueError("Correo inválido")

    def desactivar_perfil(self):
        self.activo = False
        self.ultimo_acceso = "2023-10-26"

    def hacer_administrador(self):
        self.rol = "administrador"