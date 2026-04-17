def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    while reintentos > 0:
        try:
            dato = int(input(mensaje))
            if minimo <= dato <= maximo:
                print(" Número válido ingresado:", dato)  # mensaje de éxito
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
            dato = float(input(mensaje))  # siempre devuelve string, lo convertimos a float
            if minimo <= dato <= maximo:
                print(" Número válido ingresado:", dato)  # mensaje de éxito
                return dato
            else:
                print(mensaje_error)
        except ValueError:
            print(mensaje_error)
        reintentos -= 1
    return None




