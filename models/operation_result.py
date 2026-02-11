
"""
Clase OperationResult
Maneja las respuestas de las operaciones del sistema
"""

class OperationResult:
    """
    Clase para estandarizar las respuestas de las operaciones del sistema
    
    Attributes:
        message (str): Mensaje descriptivo de la operación
        success (bool): Indica si la operación fue exitosa
        data (any): Datos adicionales retornados por la operación
    """
    
    def __init__(self, message: str, success: bool, data=None):
        """
        Constructor de OperationResult
        
        Args:
            message (str): Mensaje de la operación
            success (bool): Estado de éxito de la operación
            data (any, optional): Datos retornados. Defaults to None.
        """
        self.message = message
        self.success = success
        self.data = data
    
    def __str__(self):
        """Representación en string del resultado"""
        status = "✓ ÉXITO" if self.success else "✗ ERROR"
        return f"[{status}] {self.message}"
    
    def __repr__(self):
        """Representación para debugging"""
        return f"OperationResult(message='{self.message}', success={self.success}, data={self.data})"