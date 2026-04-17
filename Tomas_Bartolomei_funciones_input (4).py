


def get_string(longitud: int, mensaje: str, mensaje_error: str, reintentos: int) -> str | None:
   
    while reintentos > 0:
        dato = input(mensaje)
        if len(dato) == longitud:
            print(" Cadena válida ingresada:", dato)  # mensaje de éxito
            return dato
        else:
            print(mensaje_error)
            reintentos -= 1
    return None


if __name__ == "__main__":
    nombre = get_string(5, "Ingrese un nombre de 5 letras: ", " Longitud incorrecta", 3)
    print("Resultado final nombre:", nombre)


