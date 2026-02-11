
"""
Sistema Service
Contiene la lógica principal del sistema de gestión
"""

from models.operation_result import OperationResult
from models.estudiante import EstudiantePresencial, EstudianteDistancia
from models.grupo import Grupo
from models.asignatura import Asignatura
from models.docente import Docente


class SistemaService:
    """
    Servicio principal que gestiona todo el sistema
    Mantiene el estado en memoria usando arrays
    """
    
    def __init__(self):
        """Constructor del servicio"""
        self.docente = None
    
    def inicializar_docente(self, nombre: str, identificacion: str, codigo_empleado: str):
        """
        Inicializa el docente del sistema
        
        Args:
            nombre (str): Nombre del docente
            identificacion (str): ID del docente
            codigo_empleado (str): Código de empleado
            
        Returns:
            OperationResult: Resultado de la operación
        """
        try:
            self.docente = Docente(nombre, identificacion, codigo_empleado)
            return OperationResult(
                f"Docente {nombre} inicializado correctamente",
                True,
                self.docente
            )
        except Exception as e:
            return OperationResult(
                f"Error al inicializar docente: {str(e)}",
                False
            )
    
    def crear_asignatura(self, codigo: str, nombre: str):
        """
        Crea una nueva asignatura
        
        Args:
            codigo (str): Código de la asignatura
            nombre (str): Nombre de la asignatura
            
        Returns:
            OperationResult: Resultado de la operación
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            asignatura = Asignatura(codigo, nombre)
            return self.docente.agregar_asignatura(asignatura)
            
        except Exception as e:
            return OperationResult(
                f"Error al crear asignatura: {str(e)}",
                False
            )
    
    def crear_grupo(self, codigo_asignatura: str, codigo_grupo: str):
        """
        Crea un nuevo grupo en una asignatura
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            codigo_grupo (str): Código del nuevo grupo
            
        Returns:
            OperationResult: Resultado de la operación
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            # Buscar la asignatura
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            grupo = Grupo(codigo_grupo)
            
            return asignatura.agregar_grupo(grupo)
            
        except Exception as e:
            return OperationResult(
                f"Error al crear grupo: {str(e)}",
                False
            )
    
    def agregar_estudiante(self, codigo_asignatura: str, codigo_grupo: str,
                          nombre: str, identificacion: str, matricula: str,
                          tipo: str, info_adicional: str = ""):
        """
        Agrega un estudiante a un grupo
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            codigo_grupo (str): Código del grupo
            nombre (str): Nombre del estudiante
            identificacion (str): ID del estudiante
            matricula (str): Matrícula del estudiante
            tipo (str): Tipo de estudiante ('presencial' o 'distancia')
            info_adicional (str): Aula (presencial) o Plataforma (distancia)
            
        Returns:
            OperationResult: Resultado de la operación
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            # Buscar asignatura
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            
            # Buscar grupo
            resultado = asignatura.buscar_grupo_por_codigo(codigo_grupo)
            if not resultado.success:
                return resultado
            
            grupo = resultado.data
            
            # Crear estudiante según tipo (polimorfismo)
            if tipo.lower() == 'presencial':
                estudiante = EstudiantePresencial(nombre, identificacion, matricula, info_adicional)
            elif tipo.lower() == 'distancia':
                estudiante = EstudianteDistancia(nombre, identificacion, matricula, 
                                                info_adicional if info_adicional else "Moodle")
            else:
                return OperationResult(
                    f"Tipo de estudiante no válido: {tipo}. Use 'presencial' o 'distancia'",
                    False
                )
            
            return grupo.agregar_estudiante(estudiante)
            
        except Exception as e:
            return OperationResult(
                f"Error al agregar estudiante: {str(e)}",
                False
            )
    
    def registrar_calificacion(self, codigo_asignatura: str, codigo_grupo: str,
                              matricula: str, calificacion: float, tipo: str = "Examen"):
        """
        Registra una calificación para un estudiante
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            codigo_grupo (str): Código del grupo
            matricula (str): Matrícula del estudiante
            calificacion (float): Nota obtenida (0-100)
            tipo (str): Tipo de evaluación
            
        Returns:
            OperationResult: Resultado de la operación
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            # Validar calificación
            if calificacion < 0 or calificacion > 100:
                return OperationResult(
                    "La calificación debe estar entre 0 y 100",
                    False
                )
            
            # Buscar asignatura
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            
            # Buscar grupo
            resultado = asignatura.buscar_grupo_por_codigo(codigo_grupo)
            if not resultado.success:
                return resultado
            
            grupo = resultado.data
            
            # Buscar estudiante
            resultado = grupo.buscar_estudiante_por_matricula(matricula)
            if not resultado.success:
                return resultado
            
            estudiante = resultado.data
            
            # Agregar calificación
            estudiante.agregar_calificacion(calificacion, tipo)
            
            return OperationResult(
                f"Calificación de {calificacion} registrada para {estudiante.nombre}",
                True,
                {
                    'estudiante': estudiante.nombre,
                    'calificacion': calificacion,
                    'tipo': tipo,
                    'promedio': estudiante.calcular_promedio()
                }
            )
            
        except Exception as e:
            return OperationResult(
                f"Error al registrar calificación: {str(e)}",
                False
            )
    
    def obtener_listado_calificaciones(self, codigo_asignatura: str, codigo_grupo: str):
        """
        Obtiene el listado de calificaciones de un grupo
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            codigo_grupo (str): Código del grupo
            
        Returns:
            OperationResult: Resultado con el listado
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            # Buscar asignatura
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            
            # Buscar grupo
            resultado = asignatura.buscar_grupo_por_codigo(codigo_grupo)
            if not resultado.success:
                return resultado
            
            grupo = resultado.data
            
            return grupo.obtener_listado_calificaciones()
            
        except Exception as e:
            return OperationResult(
                f"Error al obtener listado: {str(e)}",
                False
            )
    
    def calcular_porcentaje_aprobados(self, codigo_asignatura: str, codigo_grupo: str,
                                     nota_minima: float = 70.0):
        """
        Calcula el porcentaje de aprobados en un grupo
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            codigo_grupo (str): Código del grupo
            nota_minima (float): Nota mínima para aprobar
            
        Returns:
            OperationResult: Resultado con las estadísticas
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            # Buscar asignatura
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            
            # Buscar grupo
            resultado = asignatura.buscar_grupo_por_codigo(codigo_grupo)
            if not resultado.success:
                return resultado
            
            grupo = resultado.data
            
            return grupo.calcular_porcentaje_aprobados(nota_minima)
            
        except Exception as e:
            return OperationResult(
                f"Error al calcular porcentaje: {str(e)}",
                False
            )
    
    def listar_asignaturas(self):
        """
        Lista todas las asignaturas del docente
        
        Returns:
            OperationResult: Resultado con las asignaturas
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            if not self.docente.asignaturas:
                return OperationResult(
                    "No hay asignaturas registradas",
                    False
                )
            
            return OperationResult(
                f"Se encontraron {len(self.docente.asignaturas)} asignaturas",
                True,
                self.docente.asignaturas
            )
            
        except Exception as e:
            return OperationResult(
                f"Error al listar asignaturas: {str(e)}",
                False
            )
    
    def listar_grupos(self, codigo_asignatura: str):
        """
        Lista los grupos de una asignatura
        
        Args:
            codigo_asignatura (str): Código de la asignatura
            
        Returns:
            OperationResult: Resultado con los grupos
        """
        try:
            if not self.docente:
                return OperationResult(
                    "Debe inicializar un docente primero",
                    False
                )
            
            resultado = self.docente.buscar_asignatura_por_codigo(codigo_asignatura)
            if not resultado.success:
                return resultado
            
            asignatura = resultado.data
            
            if not asignatura.grupos:
                return OperationResult(
                    "No hay grupos registrados en esta asignatura",
                    False
                )
            
            return OperationResult(
                f"Se encontraron {len(asignatura.grupos)} grupos",
                True,
                asignatura.grupos
            )
            
        except Exception as e:
            return OperationResult(
                f"Error al listar grupos: {str(e)}",
                False
            )