"""
Sistema de Gestión de Estudiantes
Aplicación principal para gestión de estudiantes, asignaturas y calificaciones

Autor: [Tu Nombre]
Fecha: Febrero 2026
"""

from services.sistema_service import SistemaService
from utils.menu import Menu


class AplicacionGestion:
    """
    Clase principal de la aplicación
    Coordina la interfaz de usuario con el servicio del sistema
    """
    
    def __init__(self):
        """Constructor de la aplicación"""
        self.sistema = SistemaService()
        self.ejecutando = True
    
    def ejecutar(self):
        """Método principal que ejecuta la aplicación"""
        Menu.limpiar_pantalla()
        print("\n¡Bienvenido al Sistema de Gestión de Estudiantes!")
        Menu.pausar()
        
        # Loop principal
        while self.ejecutando:
            self.mostrar_menu_principal()
    
    def mostrar_menu_principal(self):
        """Muestra y gestiona el menú principal"""
        Menu.limpiar_pantalla()
        Menu.mostrar_menu_principal()
        
        opcion = Menu.solicitar_opcion()
        
        if opcion == '1':
            self.inicializar_docente()
        elif opcion == '2':
            self.menu_asignaturas()
        elif opcion == '3':
            self.menu_grupos()
        elif opcion == '4':
            self.menu_estudiantes()
        elif opcion == '5':
            self.menu_calificaciones()
        elif opcion == '6':
            self.menu_reportes()
        elif opcion == '0':
            self.salir()
        else:
            print("\n❌ Opción no válida")
            Menu.pausar()
    
    def inicializar_docente(self):
        """Inicializa los datos del docente"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("INICIALIZAR DOCENTE")
        
        nombre = Menu.solicitar_texto("Nombre completo del docente")
        identificacion = Menu.solicitar_texto("Identificación")
        codigo_empleado = Menu.solicitar_texto("Código de empleado")
        
        resultado = self.sistema.inicializar_docente(nombre, identificacion, codigo_empleado)
        Menu.mostrar_resultado(resultado)
        
        if resultado.success:
            print(f"\n{resultado.data.mostrar_info()}")
        
        Menu.pausar()
    
    def menu_asignaturas(self):
        """Gestiona el menú de asignaturas"""
        while True:
            Menu.limpiar_pantalla()
            Menu.mostrar_menu_asignaturas()
            
            opcion = Menu.solicitar_opcion()
            
            if opcion == '1':
                self.crear_asignatura()
            elif opcion == '2':
                self.listar_asignaturas()
            elif opcion == '0':
                break
            else:
                print("\n❌ Opción no válida")
                Menu.pausar()
    
    def crear_asignatura(self):
        """Crea una nueva asignatura"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("CREAR NUEVA ASIGNATURA")
        
        codigo = Menu.solicitar_texto("Código de la asignatura (ej: MAT101)")
        nombre = Menu.solicitar_texto("Nombre de la asignatura")
        
        resultado = self.sistema.crear_asignatura(codigo, nombre)
        Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def listar_asignaturas(self):
        """Lista todas las asignaturas"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("LISTADO DE ASIGNATURAS")
        
        resultado = self.sistema.listar_asignaturas()
        
        if resultado.success:
            print(f"\n{resultado.message}\n")
            for i, asig in enumerate(resultado.data, 1):
                print(f"{i}. {asig}")
        else:
            Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def menu_grupos(self):
        """Gestiona el menú de grupos"""
        while True:
            Menu.limpiar_pantalla()
            Menu.mostrar_menu_grupos()
            
            opcion = Menu.solicitar_opcion()
            
            if opcion == '1':
                self.crear_grupo()
            elif opcion == '2':
                self.listar_grupos()
            elif opcion == '0':
                break
            else:
                print("\n❌ Opción no válida")
                Menu.pausar()
    
    def crear_grupo(self):
        """Crea un nuevo grupo"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("CREAR NUEVO GRUPO")
        
        # Mostrar asignaturas disponibles
        resultado = self.sistema.listar_asignaturas()
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return
        
        print("\nAsignaturas disponibles:")
        for i, asig in enumerate(resultado.data, 1):
            print(f"{i}. {asig}")
        
        codigo_asignatura = Menu.solicitar_texto("\nCódigo de la asignatura")
        codigo_grupo = Menu.solicitar_texto("Código del grupo (ej: A, B, 01)")
        
        resultado = self.sistema.crear_grupo(codigo_asignatura, codigo_grupo)
        Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def listar_grupos(self):
        """Lista los grupos de una asignatura"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("LISTADO DE GRUPOS")
        
        # Mostrar asignaturas
        resultado = self.sistema.listar_asignaturas()
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return
        
        print("\nAsignaturas disponibles:")
        for i, asig in enumerate(resultado.data, 1):
            print(f"{i}. {asig}")
        
        codigo_asignatura = Menu.solicitar_texto("\nCódigo de la asignatura")
        
        resultado = self.sistema.listar_grupos(codigo_asignatura)
        
        if resultado.success:
            print(f"\n{resultado.message}\n")
            for i, grupo in enumerate(resultado.data, 1):
                print(f"{i}. {grupo}")
        else:
            Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def menu_estudiantes(self):
        """Gestiona el menú de estudiantes"""
        while True:
            Menu.limpiar_pantalla()
            Menu.mostrar_menu_estudiantes()
            
            opcion = Menu.solicitar_opcion()
            
            if opcion == '1':
                self.agregar_estudiante('presencial')
            elif opcion == '2':
                self.agregar_estudiante('distancia')
            elif opcion == '3':
                self.listar_estudiantes()
            elif opcion == '0':
                break
            else:
                print("\n❌ Opción no válida")
                Menu.pausar()
    
    def agregar_estudiante(self, tipo: str):
        """
        Agrega un estudiante
        
        Args:
            tipo (str): Tipo de estudiante ('presencial' o 'distancia')
        """
        Menu.limpiar_pantalla()
        tipo_titulo = "PRESENCIAL" if tipo == 'presencial' else "A DISTANCIA"
        Menu.mostrar_encabezado(f"AGREGAR ESTUDIANTE {tipo_titulo}")
        
        # Seleccionar asignatura y grupo
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        # Datos del estudiante
        print("\n--- Datos del Estudiante ---")
        nombre = Menu.solicitar_texto("Nombre completo")
        identificacion = Menu.solicitar_texto("Identificación")
        matricula = Menu.solicitar_texto("Matrícula")
        
        # Información adicional según tipo
        info_adicional = ""
        if tipo == 'presencial':
            info_adicional = Menu.solicitar_texto("Aula asignada (opcional)")
        else:
            info_adicional = Menu.solicitar_texto("Plataforma virtual (default: Moodle)")
        
        resultado = self.sistema.agregar_estudiante(
            codigo_asignatura, codigo_grupo,
            nombre, identificacion, matricula,
            tipo, info_adicional
        )
        
        Menu.mostrar_resultado(resultado)
        Menu.pausar()
    
    def listar_estudiantes(self):
        """Lista los estudiantes de un grupo"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("LISTADO DE ESTUDIANTES")
        
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        resultado = self.sistema.obtener_listado_calificaciones(codigo_asignatura, codigo_grupo)
        
        if resultado.success:
            Menu.mostrar_listado_calificaciones(resultado.data)
        else:
            Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def menu_calificaciones(self):
        """Gestiona el menú de calificaciones"""
        while True:
            Menu.limpiar_pantalla()
            Menu.mostrar_menu_calificaciones()
            
            opcion = Menu.solicitar_opcion()
            
            if opcion == '1':
                self.registrar_calificacion()
            elif opcion == '2':
                self.registrar_multiples_calificaciones()
            elif opcion == '0':
                break
            else:
                print("\n❌ Opción no válida")
                Menu.pausar()
    
    def registrar_calificacion(self):
        """Registra una calificación para un estudiante"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("REGISTRAR CALIFICACIÓN")
        
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        # Mostrar estudiantes del grupo
        resultado = self.sistema.obtener_listado_calificaciones(codigo_asignatura, codigo_grupo)
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return
        
        print("\nEstudiantes en el grupo:")
        for i, est in enumerate(resultado.data, 1):
            print(f"{i}. {est['matricula']} - {est['nombre']}")
        
        # Solicitar datos de la calificación
        print("\n--- Datos de la Calificación ---")
        matricula = Menu.solicitar_texto("Matrícula del estudiante")
        calificacion = Menu.solicitar_numero("Calificación (0-100)")
        
        if calificacion is None:
            Menu.pausar()
            return
        
        tipo = Menu.solicitar_texto("Tipo de evaluación (Examen/Práctica/Tarea)")
        
        resultado = self.sistema.registrar_calificacion(
            codigo_asignatura, codigo_grupo,
            matricula, calificacion, tipo
        )
        
        Menu.mostrar_resultado(resultado)
        
        if resultado.success:
            print(f"\nPromedio actual del estudiante: {resultado.data['promedio']:.2f}")
        
        Menu.pausar()
    
    def registrar_multiples_calificaciones(self):
        """Registra calificaciones para múltiples estudiantes"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("REGISTRAR MÚLTIPLES CALIFICACIONES")
        
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        tipo = Menu.solicitar_texto("Tipo de evaluación para todos (Examen/Práctica/Tarea)")
        
        # Mostrar estudiantes
        resultado = self.sistema.obtener_listado_calificaciones(codigo_asignatura, codigo_grupo)
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return
        
        estudiantes = resultado.data
        print(f"\nRegistrando calificaciones para {len(estudiantes)} estudiantes...\n")
        
        exitosos = 0
        for est in estudiantes:
            print(f"\nEstudiante: {est['nombre']} ({est['matricula']})")
            calificacion = Menu.solicitar_numero("  Calificación (0-100)")
            
            if calificacion is not None:
                resultado = self.sistema.registrar_calificacion(
                    codigo_asignatura, codigo_grupo,
                    est['matricula'], calificacion, tipo
                )
                
                if resultado.success:
                    exitosos += 1
                    print(f"  ✓ Registrada - Promedio: {resultado.data['promedio']:.2f}")
                else:
                    print(f"  ✗ Error: {resultado.message}")
        
        print(f"\n\n✓ Se registraron {exitosos} de {len(estudiantes)} calificaciones")
        Menu.pausar()
    
    def menu_reportes(self):
        """Gestiona el menú de reportes"""
        while True:
            Menu.limpiar_pantalla()
            Menu.mostrar_menu_reportes()
            
            opcion = Menu.solicitar_opcion()
            
            if opcion == '1':
                self.ver_listado_calificaciones()
            elif opcion == '2':
                self.calcular_porcentaje_aprobados()
            elif opcion == '3':
                self.resumen_general()
            elif opcion == '0':
                break
            else:
                print("\n❌ Opción no válida")
                Menu.pausar()
    
    def ver_listado_calificaciones(self):
        """Muestra el listado completo de calificaciones"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("LISTADO DE CALIFICACIONES")
        
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        resultado = self.sistema.obtener_listado_calificaciones(codigo_asignatura, codigo_grupo)
        
        if resultado.success:
            Menu.mostrar_listado_calificaciones(resultado.data)
        else:
            Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def calcular_porcentaje_aprobados(self):
        """Calcula y muestra el porcentaje de aprobados"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("PORCENTAJE DE APROBADOS")
        
        codigo_asignatura, codigo_grupo = self.seleccionar_asignatura_y_grupo()
        if not codigo_asignatura or not codigo_grupo:
            return
        
        nota_minima = Menu.solicitar_numero("Nota mínima para aprobar (default: 70)")
        if nota_minima is None:
            nota_minima = 70.0
        
        resultado = self.sistema.calcular_porcentaje_aprobados(
            codigo_asignatura, codigo_grupo, nota_minima
        )
        
        if resultado.success:
            Menu.mostrar_estadisticas(resultado.data)
        else:
            Menu.mostrar_resultado(resultado)
        
        Menu.pausar()
    
    def resumen_general(self):
        """Muestra un resumen general del sistema"""
        Menu.limpiar_pantalla()
        Menu.mostrar_encabezado("RESUMEN GENERAL")
        
        if not self.sistema.docente:
            print("\n❌ Debe inicializar un docente primero")
            Menu.pausar()
            return
        
        print(f"\n{self.sistema.docente.mostrar_info()}\n")
        
        resultado = self.sistema.listar_asignaturas()
        if resultado.success:
            print(f"\n--- Asignaturas ({len(resultado.data)}) ---")
            for asig in resultado.data:
                print(f"\n{asig}")
                
                # Listar grupos
                res_grupos = self.sistema.listar_grupos(asig.codigo)
                if res_grupos.success:
                    for grupo in res_grupos.data:
                        print(f"  └─ {grupo}")
                        
                        # Estadísticas del grupo
                        res_stats = self.sistema.calcular_porcentaje_aprobados(
                            asig.codigo, grupo.codigo
                        )
                        if res_stats.success and res_stats.data['total'] > 0:
                            datos = res_stats.data
                            print(f"     Aprobados: {datos['aprobados']}/{datos['total']} "
                                  f"({datos['porcentaje']:.1f}%)")
        else:
            print("\n❌ No hay asignaturas registradas")
        
        Menu.pausar()
    
    def seleccionar_asignatura_y_grupo(self):
        """
        Helper para seleccionar una asignatura y un grupo
        
        Returns:
            tuple: (codigo_asignatura, codigo_grupo) o (None, None) si hay error
        """
        # Listar asignaturas
        resultado = self.sistema.listar_asignaturas()
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return None, None
        
        print("\nAsignaturas disponibles:")
        for i, asig in enumerate(resultado.data, 1):
            print(f"{i}. {asig}")
        
        codigo_asignatura = Menu.solicitar_texto("\nCódigo de la asignatura")
        
        # Listar grupos
        resultado = self.sistema.listar_grupos(codigo_asignatura)
        if not resultado.success:
            Menu.mostrar_resultado(resultado)
            Menu.pausar()
            return None, None
        
        print("\nGrupos disponibles:")
        for i, grupo in enumerate(resultado.data, 1):
            print(f"{i}. {grupo}")
        
        codigo_grupo = Menu.solicitar_texto("\nCódigo del grupo")
        
        return codigo_asignatura, codigo_grupo
    
    def salir(self):
        """Finaliza la aplicación"""
        Menu.limpiar_pantalla()
        print("\n" + "=" * 60)
        print("  Gracias por usar el Sistema de Gestión de Estudiantes")
        print("=" * 60 + "\n")
        self.ejecutando = False


def main():
    """Función principal"""
    app = AplicacionGestion()
    app.ejecutar()


if __name__ == "__main__":
    main()