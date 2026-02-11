
"""
Clase Asignatura
Representa una asignatura que puede tener múltiples grupos
"""

from models.operation_result import OperationResult
from models.grupo import Grupo


class Asignatura:
    """
    Clase que representa una asignatura
    
    Attributes:
        codigo (str): Código de la asignatura
        nombre (str): Nombre de la asignatura
        grupos (list): Array de grupos de la asignatura
    """
    
    def __init__(self, codigo: str, nombre: str):
        """
        Constructor de Asignatura
        
        Args:
            codigo (str): Código único de la asignatura
            nombre (str): Nombre de la asignatura
        """
        self._codigo = codigo
        self._nombre = nombre
        self._grupos = []  # Array de grupos
    
    @property
    def codigo(self):
        """Getter del código"""
        return self._codigo
    
    @codigo.setter
    def codigo(self, valor):
        """Setter del código"""
        self._codigo = valor
    
    @property
    def nombre(self):
        """Getter del nombre"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor):
        """Setter del nombre"""
        self._nombre = valor
    
    @property
    def grupos(self):
        """Getter de grupos"""
        return self._grupos
    
    def agregar_grupo(self, grupo: Grupo):
        """
        Agrega un grupo a la asignatura
        
        Args:
            grupo (Grupo): Objeto grupo a agregar
            
        Returns:
            OperationResult: Resultado de la operación
        """
        # Verificar que no exista un grupo con el mismo código
        for grp in self._grupos:
            if grp.codigo == grupo.codigo:
                return OperationResult(
                    f"Ya existe un grupo con código {grupo.codigo} en esta asignatura",
                    False
                )
        
        self._grupos.append(grupo)
        return OperationResult(
            f"Grupo {grupo.codigo} agregado exitosamente a {self.nombre}",
            True,
            grupo
        )
    
    def buscar_grupo_por_codigo(self, codigo: str):
        """
        Busca un grupo por su código
        
        Args:
            codigo (str): Código del grupo a buscar
            
        Returns:
            OperationResult: Resultado con el grupo encontrado o None
        """
        for grupo in self._grupos:
            if grupo.codigo == codigo:
                return OperationResult(
                    "Grupo encontrado",
                    True,
                    grupo
                )
        
        return OperationResult(
            f"No se encontró grupo con código {codigo}",
            False
        )
    
    def obtener_total_estudiantes(self):
        """
        Calcula el total de estudiantes en todos los grupos
        
        Returns:
            int: Total de estudiantes
        """
        return sum(len(grupo.estudiantes) for grupo in self._grupos)
    
    def __str__(self):
        """Representación en string"""
        total_est = self.obtener_total_estudiantes()
        return f"{self.codigo} - {self.nombre} ({len(self.grupos)} grupos, {total_est} estudiantes)"
    
    def __repr__(self):
        """Representación para debugging"""
        return f"Asignatura(codigo='{self.codigo}', nombre='{self.nombre}', grupos={len(self.grupos)})"