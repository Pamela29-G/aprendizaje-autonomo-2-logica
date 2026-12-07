import secrets
import string


class ModuloGeneracionSegura:
    """
    Módulo encargado de la generación criptográficamente segura de contraseñas.
    Implementa el 'Módulo de Generación Segura' definido en la arquitectura.
    """

    CATEGORIAS = {
        "mayusculas": string.ascii_uppercase,
        "minusculas": string.ascii_lowercase,
        "numeros": string.digits,
        "simbolos": "!@#$%^&*()-_=+[]{}|;:,.<>?/",
    }

    @classmethod
    def generar(cls, longitud: int, opciones: dict[str, bool]) -> str:
        """
        Construye el universo de caracteres, garantiza al menos 1 carácter
        de cada tipo elegido y rellena hasta completar la longitud solicitada.
        """
        conjunto_total = ""
        caracteres_obligatorios = []

        # ESTRUCTURA REPETITIVA (Bucle for):
        # Recorre las categorías activas para construir el universo de caracteres
        # y garantizar al menos un carácter obligatorio por cada tipo seleccionado.
        for clave, activo in opciones.items():
            # ESTRUCTURA LÓGICA (Condicional if):
            if activo and clave in cls.CATEGORIAS:
                alfabeto = cls.CATEGORIAS[clave]
                conjunto_total += alfabeto
                caracteres_obligatorios.append(secrets.choice(alfabeto))

        if not conjunto_total:
            raise ValueError("Error interno: conjunto de caracteres vacío.")

        restantes = longitud - len(caracteres_obligatorios)

        # ESTRUCTURA REPETITIVA (Bucle for):
        # Completa los caracteres restantes utilizando aleatoriedad criptográfica.
        caracteres_aleatorios = [
            secrets.choice(conjunto_total) for _ in range(restantes)
        ]

        password_lista = caracteres_obligatorios + caracteres_aleatorios
        cls._mezclar_seguro(password_lista)

        return "".join(password_lista)

    @staticmethod
    def _mezclar_seguro(lista: list[str]) -> None:
        """Mezcla la lista in-place usando Fisher-Yates con secrets.randbelow."""
        # ESTRUCTURA REPETITIVA (Bucle for inverso):
        for i in range(len(lista) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            lista[i], lista[j] = lista[j], lista[i]
