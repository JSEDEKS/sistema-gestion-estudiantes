
"""
Clase Docente
Representa un docente que imparte asignaturas
"""

from models.persona import Persona
from models.operation_result import OperationResult


class Docente(Persona):
    """
    Clase que representa un docente (hereda de Persona)
    
    Attributes:
        codigo_empleado (str): Código de empleado del docente
        asignaturas (list): Array de asignaturas que imparte
    """
    
    def __init__(self, nombre: str, identificacion: str, codigo_empleado: str):
        """
        Constructor de Docente
        
        Args:
            nombre (str): Nombre del docente
            identificacion (str): ID del docente
            codigo_empleado (str): Código de empleado
        """
        super().__init__(nombre, identificacion)
        self._codigo_empleado = codigo_empleado
        self._asignaturas = []  # Array de asignaturas
    
    @property
    def codigo_empleado(self):
        """Getter del código de empleado"""
        return self._codigo_empleado
    
    @codigo_empleado.setter
    def codigo_empleado(self, valor):
        """Setter del código de empleado"""
        self._codigo_empleado = valor
    
    @property
    def asignaturas(self):
        """Getter de asignaturas"""
        return self._asignaturas
    
    def agregar_asignatura(self, asignatura):
        """
        Agrega una asignatura al docente
        
        Args:
            asignatura (Asignatura): Objeto asignatura a agregar
            
        Returns:
            OperationResult: Resultado de la operación
        """
        # Verificar que no esté duplicada
        for asig in self._asignaturas:
            if asig.codigo == asignatura.codigo:
                return OperationResult(
                    f"La asignatura {asignatura.codigo} ya está asignada a este docente",
                    False
                )
        
        self._asignaturas.append(asignatura)
        return OperationResult(
            f"Asignatura {asignatura.nombre} asignada exitosamente",
            True,
            asignatura
        )
    
    def buscar_asignatura_por_codigo(self, codigo: str):
        """
        Busca una asignatura por su código
        
        Args:
            codigo (str): Código de la asignatura
            
        Returns:
            OperationResult: Resultado con la asignatura encontrada o None
        """
        for asignatura in self._asignaturas:
            if asignatura.codigo == codigo:
                return OperationResult(
                    "Asignatura encontrada",
                    True,
                    asignatura
                )
        
        return OperationResult(
            f"No se encontró asignatura con código {codigo}",
            False
        )
    
    def mostrar_info(self):
        """
        Sobreescribe el método de Persona
        Implementa polimorfismo
        """
        info = f"Docente: {self.nombre}\n"
        info += f"  ID: {self.identificacion} | Código Empleado: {self.codigo_empleado}\n"
        info += f"  Asignaturas: {len(self.asignaturas)}"
        return info
    
    def __str__(self):
        """Representación en string"""
        return f"Docente {self.nombre} ({self.codigo_empleado})"
    
    def __repr__(self):
        """Representación para debugging"""
        return f"Docente(nombre='{self.nombre}', codigo='{self.codigo_empleado}', asignaturas={len(self.asignaturas)})"