
"""
Módulo models
Contiene todas las clases del modelo de datos del sistema
"""

from models.operation_result import OperationResult
from models.persona import Persona
from models.estudiante import Estudiante, EstudiantePresencial, EstudianteDistancia
from models.grupo import Grupo
from models.asignatura import Asignatura
from models.docente import Docente

__all__ = [
    'OperationResult',
    'Persona',
    'Estudiante',
    'EstudiantePresencial',
    'EstudianteDistancia',
    'Grupo',
    'Asignatura',
    'Docente'
]