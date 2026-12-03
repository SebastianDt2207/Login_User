"""Clase de Usuario la cual contiene las credenciales del usuario"""

class Usuario:
    def __init__(self, correo: str, contrasenia: str) -> None:
        self.__correo: str = correo
        self.__contrasenia: str = contrasenia

    @property
    def correo(self):
        """Retorna el correo del usuario"""
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        if not isinstance(nuevo_correo, str) or not nuevo_correo.strip():
            raise ValueError("El correo electrónico no puede estar vacío.")

        correo_limpio = nuevo_correo.strip().lower()
        partes = correo_limpio.split("@")
        if len(partes) != 2 or not partes[0] or "." not in partes[1]:
            raise ValueError("El formato del correo electrónico no es válido.")

        self.__correo: str = correo_limpio

    @property
    def contrasenia(self):
        """Retorna la contraseña del usuario"""
        return self.__contrasenia

    @contrasenia.setter
    def contrasenia(self, nueva_contrasenia: str) -> None:
        if not isinstance(nueva_contrasenia, str) or not nueva_contrasenia.strip():
            raise ValueError("La contraseña no puede estar vacía.")

        if len(nueva_contrasenia) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres.")

        self.__contrasenia: str = nueva_contrasenia


    def __str__(self):
        """Retorna la representacion de la credencial y las oculta"""
        return f'Usuario: {self.__correo} | Contraseña: {'*' * len(self.__contrasenia)}'

