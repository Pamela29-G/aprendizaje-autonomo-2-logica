import secrets
import string


class ModuloGeneracionSegura:

    CATEGORIAS = {
        "mayusculas": string.ascii_uppercase,
        "minusculas": string.ascii_lowercase,
        "numeros": string.digits,
        "simbolos": "!@#$%&*?"
    }

    @classmethod
    def generar(cls, longitud, opciones):

        caracteres = ""
        contrasena = []

        # Recorrer las categorías seleccionadas
        for categoria, activa in opciones.items():

            if activa:
                alfabeto = cls.CATEGORIAS[categoria]
                caracteres += alfabeto

                # Agregar un carácter obligatorio
                contrasena.append(secrets.choice(alfabeto))

        # Verificar que exista alguna categoría seleccionada
        if not caracteres:
            raise ValueError("Seleccione al menos una categoría.")

        # Completar la longitud de la contraseña
        while len(contrasena) < longitud:
            contrasena.append(secrets.choice(caracteres))

        # Mezclar los caracteres
        secrets.SystemRandom().shuffle(contrasena)

        return "".join(contrasena)


# PROGRAMA PRINCIPAL

opciones = {
    "mayusculas": True,
    "minusculas": True,
    "numeros": True,
    "simbolos": True
}

resultado = ModuloGeneracionSegura.generar(12, opciones)

print("Contraseña generada:", resultado)
