
"""
Módulo de Menús
Maneja la interfaz de usuario por consola
"""

import os


class Menu:
    """
    Clase para gestionar los menús de la aplicación
    """
    
    @staticmethod
    def limpiar_pantalla():
        """Limpia la pantalla de la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def pausar():
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\nPresione Enter para continuar...")
    
    @staticmethod
    def mostrar_encabezado(titulo: str):
        """
        Muestra un encabezado formateado
        
        Args:
            titulo (str): Título a mostrar
        """
        print("\n" + "=" * 60)
        print(f"  {titulo}")
        print("=" * 60)
    
    @staticmethod
    def mostrar_menu_principal():
        """Muestra el menú principal del sistema"""
        Menu.mostrar_encabezado("SISTEMA DE GESTIÓN DE ESTUDIANTES")
        print("\n1. Inicializar Docente")
        print("2. Gestión de Asignaturas")
        print("3. Gestión de Grupos")
        print("4. Gestión de Estudiantes")
        print("5. Gestión de Calificaciones")
        print("6. Reportes y Estadísticas")
        print("0. Salir")
        print("\n" + "-" * 60)
    
    @staticmethod
    def mostrar_menu_asignaturas():
        """Muestra el menú de gestión de asignaturas"""
        Menu.mostrar_encabezado("GESTIÓN DE ASIGNATURAS")
        print("\n1. Crear nueva asignatura")
        print("2. Listar asignaturas")
        print("0. Volver al menú principal")
        print("\n" + "-" * 60)
    
    @staticmethod
    def mostrar_menu_grupos():
        """Muestra el menú de gestión de grupos"""
        Menu.mostrar_encabezado("GESTIÓN DE GRUPOS")
        print("\n1. Crear nuevo grupo")
        print("2. Listar grupos de una asignatura")
        print("0. Volver al menú principal")
        print("\n" + "-" * 60)
    
    @staticmethod
    def mostrar_menu_estudiantes():
        """Muestra el menú de gestión de estudiantes"""
        Menu.mostrar_encabezado("GESTIÓN DE ESTUDIANTES")
        print("\n1. Agregar estudiante presencial")
        print("2. Agregar estudiante a distancia")
        print("3. Listar estudiantes de un grupo")
        print("0. Volver al menú principal")
        print("\n" + "-" * 60)
    
    @staticmethod
    def mostrar_menu_calificaciones():
        """Muestra el menú de gestión de calificaciones"""
        Menu.mostrar_encabezado("GESTIÓN DE CALIFICACIONES")
        print("\n1. Registrar calificación")
        print("2. Registrar múltiples calificaciones")
        print("0. Volver al menú principal")
        print("\n" + "-" * 60)
    
    @staticmethod
    def mostrar_menu_reportes():
        """Muestra el menú de reportes"""
        Menu.mostrar_encabezado("REPORTES Y ESTADÍSTICAS")
        print("\n1. Ver listado de calificaciones")
        print("2. Calcular porcentaje de aprobados")
        print("3. Resumen general")
        print("0. Volver al menú principal")
        print("\n" + "-" * 60)
    
    @staticmethod
    def solicitar_opcion(mensaje: str = "Seleccione una opción: "):
        """
        Solicita una opción al usuario
        
        Args:
            mensaje (str): Mensaje a mostrar
            
        Returns:
            str: Opción ingresada
        """
        return input(mensaje).strip()
    
    @staticmethod
    def solicitar_texto(mensaje: str):
        """
        Solicita un texto al usuario
        
        Args:
            mensaje (str): Mensaje a mostrar
            
        Returns:
            str: Texto ingresado
        """
        return input(f"{mensaje}: ").strip()
    
    @staticmethod
    def solicitar_numero(mensaje: str):
        """
        Solicita un número al usuario
        
        Args:
            mensaje (str): Mensaje a mostrar
            
        Returns:
            float: Número ingresado o None si hay error
        """
        try:
            return float(input(f"{mensaje}: ").strip())
        except ValueError:
            print("❌ Error: Debe ingresar un número válido")
            return None
    
    @staticmethod
    def mostrar_resultado(resultado):
        """
        Muestra el resultado de una operación
        
        Args:
            resultado (OperationResult): Resultado a mostrar
        """
        if resultado.success:
            print(f"\n✓ {resultado.message}")
        else:
            print(f"\n✗ {resultado.message}")
    
    @staticmethod
    def mostrar_listado_calificaciones(listado: list):
        """
        Muestra un listado de calificaciones formateado
        
        Args:
            listado (list): Lista de estudiantes con sus calificaciones
        """
        if not listado:
            print("\nNo hay estudiantes para mostrar")
            return
        
        print("\n" + "=" * 100)
        print(f"{'Matrícula':<12} {'Nombre':<25} {'Tipo':<20} {'Promedio':<10} {'Estado':<10}")
        print("-" * 100)
        
        for est in listado:
            estado = "APROBADO ✓" if est['aprobado'] else "REPROBADO ✗"
            tipo = est['tipo'].replace("Estudiante ", "")
            
            print(f"{est['matricula']:<12} {est['nombre']:<25} {tipo:<20} "
                  f"{est['promedio']:>8.2f}  {estado:<10}")
            
            if est['calificaciones']:
                print(f"  → Calificaciones: ", end="")
                califs = [f"{c['tipo']}: {c['nota']:.1f}" for c in est['calificaciones']]
                print(", ".join(califs))
        
        print("=" * 100)
    
    @staticmethod
    def mostrar_estadisticas(datos: dict):
        """
        Muestra estadísticas de aprobación
        
        Args:
            datos (dict): Diccionario con las estadísticas
        """
        print("\n" + "=" * 60)
        print("  ESTADÍSTICAS DE APROBACIÓN")
        print("=" * 60)
        print(f"\nTotal de estudiantes:     {datos['total']}")
        print(f"Estudiantes aprobados:    {datos['aprobados']} ({datos['porcentaje']:.2f}%)")
        print(f"Estudiantes reprobados:   {datos['reprobados']} ({100-datos['porcentaje']:.2f}%)")
        print("\n" + "=" * 60)
    
    @staticmethod
    def confirmar(mensaje: str):
        """
        Solicita confirmación al usuario
        
        Args:
            mensaje (str): Mensaje de confirmación
            
        Returns:
            bool: True si confirma, False en caso contrario
        """
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        return respuesta == 's' or respuesta == 'si'