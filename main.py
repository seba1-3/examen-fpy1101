from funciones import *


def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")


def main():
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
    }
    inscripciones = {
        'F001': [14990, 30],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
    }

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, planes, inscripciones)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, planes, inscripciones)

        elif opcion == 3:
            seguir = "s"
            while seguir == "s":
                codigo = input("Ingrese código del plan: ")
                nuevo = input("Ingrese nuevo precio: ")
                if not validar_precio(nuevo):
                    print("El precio debe ser un entero mayor que cero")
                elif actualizar_precio(codigo, int(nuevo), inscripciones):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                seguir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcion == 4:
            codigo = input("Ingrese código del plan: ")
            nombre = input("Ingrese nombre del plan: ")
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            duracion = input("Ingrese duración (meses): ")
            piscina = input("¿Incluye acceso a piscina? (s/n): ")
            clases = input("¿Incluye clases grupales? (s/n): ")
            horario = input("Ingrese horario: ")
            precio = input("Ingrese precio: ")
            cupos = input("Ingrese cupos: ")

            if not validar_codigo(codigo):
                print("El código no es válido")
            elif not validar_nombre(nombre):
                print("El nombre no es válido")
            elif not validar_tipo(tipo):
                print("El tipo debe ser mensual, trimestral o anual")
            elif not validar_duracion(duracion):
                print("La duración debe ser un entero mayor que cero")
            elif not validar_acceso_piscina(piscina):
                print("Acceso a piscina debe ser s o n")
            elif not validar_incluye_clases(clases):
                print("Incluye clases debe ser s o n")
            elif not validar_horario(horario):
                print("El horario no es válido")
            elif not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero")
            elif not validar_cupos(cupos):
                print("Los cupos deben ser un entero mayor o igual a cero")
            else:
                acceso = piscina.strip().lower() == "s"
                incluye = clases.strip().lower() == "s"
                agregado = agregar_plan(codigo.strip(), nombre.strip(),
                                        tipo.strip().lower(), int(duracion),
                                        acceso, incluye, horario.strip(),
                                        int(precio), int(cupos),
                                        planes, inscripciones)
                if agregado:
                    print("Plan agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del plan a eliminar: ")
            if eliminar_plan(codigo, planes, inscripciones):
                print("Plan eliminado")
            else:
                print("El código no existe")

    print("Programa finalizado.")


main()