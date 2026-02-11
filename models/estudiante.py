
"""
Clases de Estudiante
Implementa herencia y polimorfismo para diferentes tipos de estudiantes
"""

from models.persona import Persona


class Estudiante(Persona):
    """
    Clase base para estudiantes (hereda de Persona)
    
    Attributes:
        matricula (str): Matrícula del estudiante
        calificaciones (list): Lista de calificaciones del estudiante
    """
    
    def __init__(self, nombre: str, identificacion: str, matricula: str):
        """
        Constructor de Estudiante
        
        Args:
            nombre (str): Nombre del estudiante
            identificacion (str): ID del estudiante
            matricula (str): Matrícula única del estudiante
        """
        super().__init__(nombre, identificacion)
        self._matricula = matricula
        self._calificaciones = []  # Array de calificaciones
    
    @property
    def matricula(self):
        """Getter de matrícula"""
        return self._matricula
    
    @matricula.setter
    def matricula(self, valor):
        """Setter de matrícula"""
        self._matricula = valor
    
    @property
    def calificaciones(self):
        """Getter de calificaciones"""
        return self._calificaciones
    
    def agregar_calificacion(self, calificacion: float, tipo: str = "Examen"):
        """
        Agrega una calificación al estudiante
        
        Args:
            calificacion (float): Nota obtenida (0-100)
            tipo (str): Tipo de evaluación (Examen, Práctica, etc.)
        """
        self._calificaciones.append({
            'nota': calificacion,
            'tipo': tipo
        })
    
    def calcular_promedio(self):
        """
        Calcula el promedio de calificaciones
        
        Returns:
            float: Promedio de calificaciones o 0 si no hay calificaciones
        """
        if not self._calificaciones:
            return 0.0
        
        suma = sum(cal['nota'] for cal in self._calificaciones)
        return suma / len(self._calificaciones)
    
    def esta_aprobado(self, nota_minima: float = 70.0):
        """
        Verifica si el estudiante está aprobado
        
        Args:
            nota_minima (float): Nota mínima para aprobar
            
        Returns:
            bool: True si está aprobado, False en caso contrario
        """
        promedio = self.calcular_promedio()
        return promedio >= nota_minima
    
    def get_tipo_estudiante(self):
        """
        Retorna el tipo de estudiante
        Método para ser sobreescrito (polimorfismo)
        
        Returns:
            str: Tipo de estudiante
        """
        return "Estudiante"
    
    def mostrar_info(self):
        """
        Sobreescribe el método de Persona para mostrar información del estudiante
        Implementa polimorfismo
        """
        promedio = self.calcular_promedio()
        estado = "APROBADO" if self.esta_aprobado() else "REPROBADO"
        
        info = f"{self.get_tipo_estudiante()}: {self.nombre}\n"
        info += f"  ID: {self.identificacion} | Matrícula: {self.matricula}\n"
        info += f"  Promedio: {promedio:.2f} | Estado: {estado}\n"
        info += f"  Calificaciones: {len(self.calificaciones)}"
        
        return info
    
    def __str__(self):
        """Representación en string"""
        return f"{self.get_tipo_estudiante()} - {self.nombre} ({self.matricula})"


class EstudiantePresencial(Estudiante):
    """
    Clase derivada para estudiantes presenciales
    Implementa herencia de Estudiante
    """
    
    def __init__(self, nombre: str, identificacion: str, matricula: str, aula: str = ""):
        """
        Constructor de EstudiantePresencial
        
        Args:
            nombre (str): Nombre del estudiante
            identificacion (str): ID del estudiante
            matricula (str): Matrícula del estudiante
            aula (str): Aula asignada
        """
        super().__init__(nombre, identificacion, matricula)
        self._aula = aula
    
    @property
    def aula(self):
        """Getter del aula"""
        return self._aula
    
    @aula.setter
    def aula(self, valor):
        """Setter del aula"""
        self._aula = valor
    
    def get_tipo_estudiante(self):
        """
        Sobreescribe el método para indicar que es presencial
        Implementa polimorfismo
        """
        return "Estudiante Presencial"
    
    def mostrar_info(self):
        """
        Sobreescribe el método para incluir información del aula
        Implementa polimorfismo
        """
        info = super().mostrar_info()
        if self._aula:
            info += f" | Aula: {self._aula}"
        return info


class EstudianteDistancia(Estudiante):
    """
    Clase derivada para estudiantes a distancia
    Implementa herencia de Estudiante
    """
    
    def __init__(self, nombre: str, identificacion: str, matricula: str, 
                 plataforma: str = "Moodle"):
        """
        Constructor de EstudianteDistancia
        
        Args:
            nombre (str): Nombre del estudiante
            identificacion (str): ID del estudiante
            matricula (str): Matrícula del estudiante
            plataforma (str): Plataforma virtual utilizada
        """
        super().__init__(nombre, identificacion, matricula)
        self._plataforma = plataforma
    
    @property
    def plataforma(self):
        """Getter de plataforma"""
        return self._plataforma
    
    @plataforma.setter
    def plataforma(self, valor):
        """Setter de plataforma"""
        self._plataforma = valor
    
    def get_tipo_estudiante(self):
        """
        Sobreescribe el método para indicar que es a distancia
        Implementa polimorfismo
        """
        return "Estudiante a Distancia"
    
    def mostrar_info(self):
        """
        Sobreescribe el método para incluir información de la plataforma
        Implementa polimorfismo
        """
        info = super().mostrar_info()
        info += f" | Plataforma: {self._plataforma}"
        return info