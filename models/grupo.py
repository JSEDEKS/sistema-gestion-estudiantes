
"""
Clase Grupo
Representa un grupo de estudiantes dentro de una asignatura
"""

from models.operation_result import OperationResult


class Grupo:
    """
    Clase que representa un grupo de estudiantes
    
    Attributes:
        codigo (str): Código identificador del grupo
        estudiantes (list): Array de estudiantes del grupo
    """
    
    def __init__(self, codigo: str):
        """
        Constructor de Grupo
        
        Args:
            codigo (str): Código del grupo (ej: "A", "B", "01", etc.)
        """
        self._codigo = codigo
        self._estudiantes = []  # Array de estudiantes
    
    @property
    def codigo(self):
        """Getter del código"""
        return self._codigo
    
    @codigo.setter
    def codigo(self, valor):
        """Setter del código"""
        self._codigo = valor
    
    @property
    def estudiantes(self):
        """Getter de estudiantes"""
        return self._estudiantes
    
    def agregar_estudiante(self, estudiante):
        """
        Agrega un estudiante al grupo
        
        Args:
            estudiante (Estudiante): Objeto estudiante a agregar
            
        Returns:
            OperationResult: Resultado de la operación
        """
        # Verificar que no esté duplicado por matrícula
        for est in self._estudiantes:
            if est.matricula == estudiante.matricula:
                return OperationResult(
                    f"El estudiante con matrícula {estudiante.matricula} ya existe en el grupo",
                    False
                )
        
        self._estudiantes.append(estudiante)
        return OperationResult(
            f"Estudiante {estudiante.nombre} agregado exitosamente al grupo {self.codigo}",
            True,
            estudiante
        )
    
    def buscar_estudiante_por_matricula(self, matricula: str):
        """
        Busca un estudiante por su matrícula
        
        Args:
            matricula (str): Matrícula a buscar
            
        Returns:
            OperationResult: Resultado con el estudiante encontrado o None
        """
        for estudiante in self._estudiantes:
            if estudiante.matricula == matricula:
                return OperationResult(
                    "Estudiante encontrado",
                    True,
                    estudiante
                )
        
        return OperationResult(
            f"No se encontró estudiante con matrícula {matricula}",
            False
        )
    
    def calcular_porcentaje_aprobados(self, nota_minima: float = 70.0):
        """
        Calcula el porcentaje de estudiantes aprobados en el grupo
        
        Args:
            nota_minima (float): Nota mínima para aprobar
            
        Returns:
            OperationResult: Resultado con el porcentaje calculado
        """
        if not self._estudiantes:
            return OperationResult(
                "No hay estudiantes en el grupo",
                False,
                {'porcentaje': 0, 'aprobados': 0, 'total': 0}
            )
        
        aprobados = sum(1 for est in self._estudiantes if est.esta_aprobado(nota_minima))
        total = len(self._estudiantes)
        porcentaje = (aprobados / total) * 100 if total > 0 else 0
        
        datos = {
            'porcentaje': porcentaje,
            'aprobados': aprobados,
            'reprobados': total - aprobados,
            'total': total
        }
        
        return OperationResult(
            f"Porcentaje de aprobados: {porcentaje:.2f}%",
            True,
            datos
        )
    
    def obtener_listado_calificaciones(self):
        """
        Obtiene un listado con las calificaciones de todos los estudiantes
        
        Returns:
            OperationResult: Resultado con el listado de calificaciones
        """
        if not self._estudiantes:
            return OperationResult(
                "No hay estudiantes en el grupo",
                False
            )
        
        listado = []
        for estudiante in self._estudiantes:
            listado.append({
                'matricula': estudiante.matricula,
                'nombre': estudiante.nombre,
                'tipo': estudiante.get_tipo_estudiante(),
                'promedio': estudiante.calcular_promedio(),
                'calificaciones': estudiante.calificaciones,
                'aprobado': estudiante.esta_aprobado()
            })
        
        return OperationResult(
            f"Listado generado para {len(listado)} estudiantes",
            True,
            listado
        )
    
    def __str__(self):
        """Representación en string"""
        return f"Grupo {self.codigo} ({len(self.estudiantes)} estudiantes)"
    
    def __repr__(self):
        """Representación para debugging"""
        return f"Grupo(codigo='{self.codigo}', estudiantes={len(self.estudiantes)})"