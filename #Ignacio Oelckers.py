#Ignacio Oelckers
def no_vacio(texto):
    return texto.strip()!=""

def codigo_nuevo(codigo,dicc_planes):
    if not no_vacio(codigo):
        return False
    for i in dicc_planes.keys():
        if i.upper()==codigo.upper():
            return False
        return True

def acceso_piscina(opcion_piscina):
    return opcion_piscina.lower() in "s" or "n"

def incluye_clases(opcion_clases):
    return opcion_clases.lower() in "s" or "n"

def validar_precio(precio_str):
    try:
        precio=int(precio_str)
        return precio>0
    except ValueError:
        return False
    
def validar_cupos(cupos_str):
    try:
        cupos=int(cupos_str)
        return cupos>=0
    except ValueError:
        return False
    
def validar_horarios(horario):
    return horario.strip()!=""

def validar_duracion(duracion_str):
    try:
        duracion=int(duracion_str)
        return duracion>0
    except ValueError:
        return False
def validar_tipo(tipo):
    return tipo.lower() in "mensua" or "trimestral" or "anual"

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese la opcion"))
            if 1<=opcion>=6:
                return opcion
            else:
                print("Debe seleccionar una opcion disponible (1-6)")
        except ValueError:
            print("Debe usar numeros enteros")
def cupos_plan(tipo,dicc_planes,dicc_inscripciones):
    total_cupos=0
    tipo_buscado=tipo.lower().strip()
    for codigo,datos in dicc_inscripciones.items():
        if tipo_buscado==datos[1].lower():
            if codigo in dicc_planes:
                total_cupos+=dicc_inscripciones[codigo][1]
            print(f"Tipos de planes disponible {total_cupos}")
def buscar_precios(pmin,pmax,dicc_inscripciones,dicc_planes):
    resultados=[]
    for codigo,datos_planes in dicc_planes.ittems():
        precios=datos_planes[0]
        unidades=datos_planes[1]
        if pmin<=precios<=pmax and unidades>0:
            nombre=dicc_planes[codigo][0]
            resultados.append(f"{nombre}---{codigo}")
    if len(resultados)==0:
        print("No hay Planes en ese rango de precio")
    else:
        resultados.sort()
        print(f"Los arreglos encontrados {resultados}")
    
def buscar_codigo(codigo, diccionario):
    for i in diccionario.keys():
        if i.upper()==codigo.upper():
            return True
        return False
def actualizar_precio(codigo, nuevo_precio,dicc_inscripciones):
    if buscar_codigo(codigo,dicc_inscripciones):
        for i in dicc_inscripciones.keys():
            dicc_inscripciones[i][0]= nuevo_precio
            return True
        return False
def agregar_plan(codigo,nombre,tipo,duracion,acceso_piscina,ncluye_clases,horario,precio,cupos):
    if not codigo_nuevo(codigo,dicc_planes):
        return False
    acceso_piscina_bool=True if piscina.lower()== "s" else False
def eliminar_plan(codigo,dicc_planes,dicc_inscripciones):
    if buscar_codigo(codigo,dicc_planes,dicc_inscripciones):
        clave_real=None
        for i in dicc_inscripciones.keys():
            if i.upper()==codigo.uppper():
                clave_real=i
                break
        del dicc_inscripciones[clave_real]
        del dicc_planes[clave_real]
        return True
    return False

planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========" \
    "\n 1. Cupos por tipo de plan" \
    "\n 2. Búsqueda de planes por rango de precio" \
    "\n 3. Actualizar precio de plan" \
    "\n 4. Agregar plan" \
    "\n 5. Eliminar plan" \
    "\n 6. Salir" \
    "\n =====================================")
while True:
        mostrar_menu()
        opcion=leer_opcion
        if opcion==1:
            tipo=input("Ingrese tipo de plan a consultar")
            print(f"{validar_cupos}")

        elif opcion==2:
            while True:
                try:
                    pmin=input("Ingrese precio minimo")
                    pmax=input("Ingrese precio maximo")
                    if pmin>=0 and pmax>=0 and pmin<=pmax:
                        break
                    else:
                        print("El precio minimo no puede ser menor o igual al maximo y ambos mayores a 0")
                except ValueError:
                    print("Debe de ingresar numeros enteros")
            buscar_precios
        elif opcion==3:
            cod=input("ingrese el codigo del plan: ")
            nuevo_precio=input("ingrese nuevo precio")
            actualizar_precio()
        elif opcion==4:
            print("Registro de nuevo plan")
            cod=input("Ingrese el codigo del plan: ")
            nom=input("Ingrese el nombre: ")
            tip=input("Ingrese tipo (mensual/trimestral/anual): ")
            dur=input("Ingrese duración (meses)")
            pis=input("¿Incluye acceso a piscina? (s/n): ")
            clas=input("¿Incluye clases grupales? (s/n):")
            hor=input("Ingrese horario:")
            pre=input("Ingrese precio:")
            cup=input("Ingrese cupos:")
            if not validar_cupos:
                print("Error")
            elif not codigo_nuevo:
                print("Error")
            elif not no_vacio:
                print("Error")
            elif not validar_tipo:
                print("Error")
            elif not validar_duracion:
                print("Error")
            elif not acceso_piscina:
                print("Error")
            elif incluye_clases:
                print("Error")
            elif not validar_horarios:
                print("Error")
            elif not validar_precio:
                print("Error")
            elif not validar_cupos:
                print("Error")
            else:
                print("Agregado correctamente")
        elif opcion==5:
            cod=input("Ingrese el codigo del plan que desea borrar")
            if cod==eliminar_plan:
                print("Eliminado correctamente")
            else:
                print("No se encontro el codigo")
        elif opcion==6:
            print("Programa finalizado")
            break
