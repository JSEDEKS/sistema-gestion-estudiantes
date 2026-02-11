
"""
Clase base Persona
Representa una persona en el sistema
"""

class Persona:
    """
    Clase base que representa una persona
    
    Attributes:
        nombre (str): Nombre completo de la persona
        identificacion (str): Número de identificación único
    """
    
    def __init__(self, nombre: str, identificacion: str):
        """
        Constructor de Persona
        
        Args:
            nombre (str): Nombre completo
            identificacion (str): ID único de la persona
        """
        self._nombre = nombre
        self._identificacion = identificacion
    
    @property
    def nombre(self):
        """Getter del nombre"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor):
        """Setter del nombre"""
        self._nombre = valor
    
    @property
    def identificacion(self):
        """Getter de la identificación"""
        return self._identificacion
    
    @identificacion.setter
    def identificacion(self, valor):
        """Setter de la identificación"""
        self._identificacion = valor
    
    def mostrar_info(self):
        """
        Muestra la información básica de la persona
        Método para ser sobreescrito por clases derivadas (polimorfismo)
        """
        return f"Nombre: {self.nombre}, ID: {self.identificacion}"
    
    def __str__(self):
        """Representación en string"""
        return self.mostrar_info()
    
    def __repr__(self):
        """Representación para debugging"""
        return f"Persona(nombre='{self.nombre}', identificacion='{self.identificacion}')"