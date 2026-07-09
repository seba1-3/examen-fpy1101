def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
        except ValueError:
            print("Debe seleccionar una opción válida")
            continue
        if 1 <= opcion <= 6:
            return opcion
        print("Debe seleccionar una opción válida")


def clave_real(codigo, diccionario):
    codigo = codigo.strip().lower()
    for clave in diccionario:
        if clave.lower() == codigo:
            return clave
    return None


def buscar_codigo(codigo, diccionario):
    return clave_real(codigo, diccionario) is not None


def cupos_tipo(tipo, planes, inscripciones):
    tipo = tipo.strip().lower()
    total = 0
    for codigo in planes:
        if planes[codigo][1].lower() == tipo:
            total += inscripciones[codigo][1]
    print("El total de cupos disponibles es:", total)


def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultado = []
    for codigo in inscripciones:
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]
        if p_min <= precio <= p_max and cupos != 0:
            nombre = planes[codigo][0]
            resultado.append(nombre + "--" + codigo)
    resultado.sort()
    if len(resultado) == 0:
        print("No hay planes en ese rango de precios.")
    else:
        print("Los planes encontrados son:", resultado)


def actualizar_precio(codigo, nuevo_precio, inscripciones):
    if not buscar_codigo(codigo, inscripciones):
        return False
    clave = clave_real(codigo, inscripciones)
    inscripciones[clave][0] = nuevo_precio
    return True


def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina,
                 incluye_clases, horario, precio, cupos,
                 planes, inscripciones):
    if buscar_codigo(codigo, planes):
        return False
    planes[codigo] = [nombre, tipo, duracion, acceso_piscina,
                      incluye_clases, horario]
    inscripciones[codigo] = [precio, cupos]
    return True


def eliminar_plan(codigo, planes, inscripciones):
    if not buscar_codigo(codigo, planes):
        return False
    clave = clave_real(codigo, planes)
    del planes[clave]
    del inscripciones[clave]
    return True


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo.strip().lower() in ("mensual", "trimestral", "anual")


def validar_duracion(duracion):
    try:
        return int(duracion) > 0
    except ValueError:
        return False


def validar_acceso_piscina(dato):
    return dato.strip().lower() in ("s", "n")


def validar_incluye_clases(dato):
    return dato.strip().lower() in ("s", "n")


def validar_horario(horario):
    return horario.strip() != ""


def validar_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False


def validar_cupos(cupos):
    try:
        return int(cupos) >= 0
    except ValueError:
        return False