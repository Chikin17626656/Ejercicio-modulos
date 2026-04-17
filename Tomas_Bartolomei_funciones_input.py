
def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    while reintentos > 0:
        try:
            dato = int(input(mensaje))
            if minimo <= dato <= maximo:
                print(" Número válido ingresado:", dato)
                return dato
            else:
                print(mensaje_error)
        except ValueError:
            print(mensaje_error)
        reintentos -= 1
    return None


def get_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float, reintentos: int) -> float | None:
    while reintentos > 0:
        try:
            dato = float(input(mensaje))
            if minimo <= dato <= maximo:
                print(" Número válido ingresado:", dato)
                return dato
            else:
                print(mensaje_error)
        except ValueError:
            print(mensaje_error)
        reintentos -= 1
    return None


def get_string(longitud: int, mensaje: str, mensaje_error: str, reintentos: int) -> str | None:
    while reintentos > 0:
        dato = input(mensaje)
        if len(dato) == longitud:
            print(" Cadena válida ingresada:", dato)
            return dato
        else:
            print(mensaje_error)
            reintentos -= 1
    return None

if __name__ == "__main__":
    edad = get_int("Ingrese su edad (0-120): ", " Edad inválida", 0, 120, 3)
    print("Resultado final edad:", edad)

    altura = get_float("Ingrese su altura en metros (0.5 - 2.5): ", " Altura inválida", 0.5, 2.5, 3)
    print("Resultado final altura:", altura)

    nombre = get_string(5, "Ingrese un nombre de 5 letras: ", " Longitud incorrecta", 3)
    print("Resultado final nombre:", nombre)
