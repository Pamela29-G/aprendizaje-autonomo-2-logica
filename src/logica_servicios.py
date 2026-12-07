from generador_seguro import ModuloGeneracionSegura


class ServicioContrasenas:
    """
    Capa de Lógica / Servicios:
    Valida reglas de negocio, coordina la generación y evalúa el nivel de seguridad.
    """

    LONGITUD_MIN = 8
    LONGITUD_MAX = 64

    @classmethod
    def validar_parametros(cls, longitud_str: str, opciones: dict[str, bool]) -> tuple[bool, str, int]:
        """
        Implementa la decisión principal del Diagrama de Flujo:
        '¿Longitud entre 8 y 64 y al menos un tipo seleccionado?'
        """
        # ESTRUCTURA LÓGICA (Control de excepciones + condicionales):
        try:
            longitud = int(longitud_str)
        except ValueError:
            return False, "Error: Debe ingresar un número entero en la longitud.", 0

        if not (cls.LONGITUD_MIN <= longitud <= cls.LONGITUD_MAX):
            return (
                False,
                f"Error: La longitud debe estar entre {cls.LONGITUD_MIN} y {cls.LONGITUD_MAX} caracteres.",
                0,
            )

        if not any(opciones.values()):
            return False, "Error: Debe seleccionar al menos un tipo de carácter.", 0

        return True, "Validación exitosa.", longitud

    @classmethod
    def evaluar_fortaleza(cls, contrasena: str, opciones: dict[str, bool]) -> tuple[str, str]:
        """Clasifica la robustez de la clave según su longitud y diversidad de caracteres."""
        # ESTRUCTURA REPETITIVA (Bucle sumatorio):
        tipos_activos = sum(1 for activo in opciones.values() if activo)
        largo = len(contrasena)

        # ESTRUCTURAS LÓGICAS ANIDADAS (if / elif / else):
        if largo >= 16 and tipos_activos >= 3:
            return "Fortaleza: Muy Alta", "#1b5e20"
        elif largo >= 12 and tipos_activos >= 2:
            return "Fortaleza: Alta", "#2e7d32"
        elif largo >= 8 and tipos_activos >= 2:
            return "Fortaleza: Media", "#ef6c00"
        else:
            return "Fortaleza: Básica (se recomienda combinar más tipos)", "#c62828"

    @classmethod
    def solicitar_generacion(cls, longitud_str: str, opciones: dict[str, bool]) -> tuple[bool, str, str, str]:
        """Coordina la validación, generación y evaluación de fortaleza."""
        es_valido, mensaje, longitud = cls.validar_parametros(longitud_str, opciones)

        if not es_valido:
            return False, mensaje, "", "#c62828"

        contrasena = ModuloGeneracionSegura.generar(longitud, opciones)
        nivel, color = cls.evaluar_fortaleza(contrasena, opciones)
        return True, contrasena, nivel, color
