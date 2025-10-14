# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias
# de cada letra en la cadena. Los espacios no deben ser considerados.

def frecuencias_letras(cadena):
    cadena = cadena.replace(" ", "")
    diccionario = {}
    for letra in cadena:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario
print(frecuencias_letras("hola mundo"))

# Explicación: primero quito los espacios, luego voy letra por letra y las cuento en un diccionario.

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()

def doblar_lista(lista):
    return list(map(lambda x: x * 2, lista))

print(doblar_lista([1, 2, 3, 4, 5]))

# Explicación: uso map con una función lambda para multiplicar cada número por 2 y lo convierto en lista.

# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe
# devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def buscar_palabras(lista, objetivo):
    return [palabra for palabra in lista if objetivo in palabra]

print(buscar_palabras(["casa", "caseta", "perro", "casualidad", "gato"], "cas"))

# Explicación: recorro la lista y me quedo solo con las palabras que contienen el objetivo.

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()

def diferencia_listas(lista1, lista2):
    return list(map(lambda x, y: x - y, lista1, lista2))

print(diferencia_listas([10, 20, 30], [1, 2, 3]))

# Explicación: uso map con una lambda que va restando cada elemento de la primera lista menos el de la segunda.

# 5. Ecribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado, que por
# defecto es 5. La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual
# que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver
# una tupla que contenga la media y el estado.

def evaluar_media(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

print(evaluar_media([4, 6, 5, 7, 8]))
print(evaluar_media([3, 4, 2], 4))

# Explicación: calculo la media, comparo con la nota de aprobado y devuelvo la media junto al estado en una tupla.

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))
print(factorial(0))

# Explicación: si el número es 0 o 1 devuelvo 1, en otro caso multiplico el número por el factorial de n-1.

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()

def tuplas_a_strings(lista):
    return list(map(lambda t: " ".join(map(str, t)), lista))

print(tuplas_a_strings([(1, 2), ("a", "b"), (True, False)]))

# Explicación: convierto cada elemento de la tupla a texto y los uno con espacios para que quede más limpio.

# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico
# o intenta dividir por cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.

def dividir():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
    except ValueError:
        print("Error: debes introducir solo números.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
    else:
        print("La división fue exitosa. El resultado es:", resultado)

dividir()

# Explicación: pido dos números, intento dividirlos y muestro si fue exitoso o hubo un error.

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista
# excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre",
# "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()

def filtrar_mascotas(lista):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, lista))

print(filtrar_mascotas(["Perro", "Gato", "Mapache", "Conejo", "Tigre"]))

# Explicación: uso filter con una lambda para quedarme solo con las mascotas que no están en la lista de prohibidas.

# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una
# excepción personalizada y maneja el error adecuadamente.

class ListaVaciaError(Exception):
    pass

def promedio(lista):
    try:
        if not lista:
            raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
        return sum(lista) / len(lista)
    except ListaVaciaError as e:
        print("Error:", e)

print(promedio([4, 6, 8, 10]))
print(promedio([]))

# Explicación: creo una excepción personalizada para cuando la lista está vacía y muestro el error si pasa eso.

# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un
# valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.

def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("Edad fuera de rango.")
        print("Edad válida:", edad)
    except ValueError as e:
        print("Error:", e)

pedir_edad()

# Explicación: convierto lo que escribe el usuario a número entero y reviso que esté en rango, si no muestro error.

# 12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa la función map()

def longitudes_palabras(frase):
    palabras = frase.split()
    return list(map(len, palabras))

print(longitudes_palabras("hola mundo python"))

# Explicación: separo la frase en palabras y con map saco la longitud de cada una.

# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en
# mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map()

def letras_mayus_minus(conjunto):
    conjunto_unico = set(conjunto)
    return list(map(lambda c: (c.upper(), c.lower()), conjunto_unico))

print(letras_mayus_minus("programacion"))

# Explicación: paso el conjunto a un set para quitar repetidos y con map genero tuplas con la letra en mayúscula y minúscula.

# 14. Crea una función que retorne las palabras de una lista de palabras que comience con una letra en especifico. Usa la
# función filter()

def palabras_por_letra(lista, letra):
    return list(filter(lambda palabra: palabra.startswith(letra), lista))

print(palabras_por_letra(["casa", "perro", "carro", "gato", "conejo"], "c"))

# Explicación: uso filter para quedarme con las palabras que empiezan con la letra indicada.

# 15. Crea una función lambda que sume 3 a cada número de una lista dada.

def sumar_tres(lista):
    return list(map(lambda x: x + 3, lista))

print(sumar_tres([1, 2, 3, 4, 5]))

# Explicación: uso map para sumar 3 a cada número y lo dejo como función normal por claridad.

# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de
# todas las palabras que sean más largas que n. Usa la función filter()

def palabras_largas(cadena, n):
    palabras = cadena.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))

print(palabras_largas("El aprendizaje de Python es divertido y útil", 5))

# Explicación: separo la cadena en palabras y con filter me quedo con las que tienen más letras que n.

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2]
# corresponde al número quinientos setenta y dos (572). Usa la función reduce()

from functools import reduce

def lista_a_numero(digitos):
    return reduce(lambda x, y: x * 10 + y, digitos)

print(lista_a_numero([5, 7, 2]))

# Explicación: con reduce voy multiplicando por 10 y sumando el siguiente dígito para formar el número completo.

# 18. Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes
# (nombre, edad, calificación) y use la función filter para extraer a los estudiantes con una calificación mayor o igual a
# 90. Usa la función filter()

def estudiantes_sobresalientes(estudiantes):
    return list(filter(lambda est: est["calificacion"] >= 90, estudiantes))

estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 85},
    {"nombre": "Marta", "edad": 21, "calificacion": 90},
    {"nombre": "Pedro", "edad": 23, "calificacion": 70}
]

print(estudiantes_sobresalientes(estudiantes))

# Explicación: con filter me quedo solo con los estudiantes cuya calificación es mayor o igual a 90.

# 19. Crea una función lambda que filtre los números impares de una lista dada.

filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

print(filtrar_impares([1, 2, 3, 4, 5, 6, 7]))

# Explicación: uso una lambda con filter para quedarme solo con los números que son impares.

# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función
# filter()

def filtrar_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

print(filtrar_enteros([1, "dos", 3, "cuatro", 5]))

# Explicación: con filter me quedo solo con los elementos que son de tipo int.

# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda

cubo = lambda x: x ** 3

print(cubo(3))
print(cubo(5))

# Explicación: uso una lambda que eleva el número al cubo con ** 3.

# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .

from functools import reduce

def producto_lista(lista):
    return reduce(lambda x, y: x * y, lista)

print(producto_lista([2, 3, 4]))
print(producto_lista([1, 5, 7]))

# Explicación: con reduce multiplico cada número de la lista hasta obtener el producto total.

# 23. Concatena una lista de palabras.Usa la función reduce() .

from functools import reduce

def concatenar_palabras(lista):
    return reduce(lambda x, y: x + y, lista)

print(concatenar_palabras(["Soy", " ", "Aritz", " ", "Lira"]))
print(concatenar_palabras(["Tengo", " ", "28", " ", "años"]))

# Explicación: con reduce voy sumando (concatenando) cada palabra de la lista hasta formar una sola cadena.

# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .

from functools import reduce

def diferencia_total(lista):
    return reduce(lambda x, y: x - y, lista)

print(diferencia_total([100, 20, 10]))
print(diferencia_total([50, 5, 5, 5]))

# Explicación: con reduce voy restando cada número de la lista al acumulado para obtener la diferencia total.

# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.

def contar_caracteres(cadena):
    return len(cadena)

print(contar_caracteres("Hola mundo"))
print(contar_caracteres("Python"))

# Explicación: uso len para contar cuántos caracteres tiene la cadena.

# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.

resto = lambda x, y: x % y

print(resto(10, 3))
print(resto(25, 4))

# Explicación: uso una lambda con el operador % para obtener el resto de la división.

# 27. Crea una función que calcule el promedio de una lista de números.

def promedio_lista(lista):
    return sum(lista) / len(lista) if lista else 0

print(promedio_lista([4, 6, 8, 10]))
print(promedio_lista([]))

# Explicación: sumo los valores y los divido por la cantidad de elementos, si la lista está vacía devuelvo 0.

# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def primer_duplicado(lista):
    vistos = set()
    for elem in lista:
        if elem in vistos:
            return elem
        vistos.add(elem)
    return None

print(primer_duplicado([1, 2, 3, 4, 2, 5]))
print(primer_duplicado([10, 20, 30]))

# Explicación: voy guardando los elementos que ya vi y cuando aparece uno repetido lo devuelvo.

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el
# carácter '#', excepto los últimos cuatro.

def enmascarar(variable):
    texto = str(variable)
    return "#" * (len(texto) - 4) + texto[-4:]

print(enmascarar(123456789))
print(enmascarar("pythonrocks"))

# Explicación: convierto la variable a texto, pongo # en todos menos en los últimos 4 caracteres.

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras
# pero en diferente orden.

def son_anagramas(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

print(son_anagramas("roma", "amor"))
print(son_anagramas("python", "typhon"))
print(son_anagramas("hola", "adios"))

# Explicación: paso las palabras a minúsculas, ordeno sus letras y comparo si son iguales.

# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en
# esa lista. Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se
# lanza una excepción.

def buscar_nombre():
    try:
        lista = input("Introduce nombres separados por comas: ").split(",")
        lista = [n.strip() for n in lista]  # limpio espacios
        nombre = input("Introduce el nombre a buscar: ").strip()
        if nombre in lista:
            print(f"El nombre '{nombre}' fue encontrado en la lista.")
        else:
            raise ValueError(f"El nombre '{nombre}' no está en la lista.")
    except ValueError as e:
        print("Error:", e)


buscar_nombre()

# Explicación: pido una lista de nombres, después un nombre a buscar y si no está lanzo una excepción.

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y
# devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona
# no trabaja aquí.

def buscar_empleado(nombre, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre:
            return empleado["puesto"]
    return f"{nombre} no trabaja aquí."

empleados = [
    {"nombre": "Ana Pérez", "puesto": "Ingeniera"},
    {"nombre": "Luis Gómez", "puesto": "Diseñador"},
    {"nombre": "Marta López", "puesto": "Analista"}
]

print(buscar_empleado("Luis Gómez", empleados))
print(buscar_empleado("Pedro García", empleados))

# Explicación: recorro la lista de empleados, si encuentro el nombre devuelvo su puesto, si no, aviso que no trabaja aquí.

# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.

sumar_listas = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))

print(sumar_listas([1, 2, 3], [4, 5, 6]))
print(sumar_listas([10, 20], [1, 2]))

# Explicación: uso una lambda con map para ir sumando cada elemento de la primera lista con el de la segunda.

# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son:
# crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para
# manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.

class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas
        }

# Caso de uso
mi_arbol = Arbol()
mi_arbol.crecer_tronco()      # crecer el tronco
mi_arbol.nueva_rama()         # añadir rama
mi_arbol.crecer_ramas()       # crecer ramas
mi_arbol.nueva_rama()         # añadir rama 2
mi_arbol.nueva_rama()         # añadir rama 3
mi_arbol.quitar_rama(2)       # quitar la rama en posición 2
print(mi_arbol.info_arbol())

# Explicación: defino la clase Arbol con tronco y ramas, implemento métodos para modificar su estado y con info_arbol muestro su situación.

# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta
# corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y
# agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no
# poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual.
# Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# 2. Agregar 50 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente=True):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene suficiente saldo.")
        self.saldo -= cantidad

    def transferir_dinero(self, destino, cantidad):
        if not self.cuenta_corriente or not destino.cuenta_corriente:
            raise ValueError("Ambos usuarios deben tener cuenta corriente.")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene suficiente saldo para transferir.")
        self.saldo -= cantidad
        destino.saldo += cantidad

    def agregar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente.")
        self.saldo += cantidad

    def __repr__(self):
        return f"UsuarioBanco(nombre={self.nombre}, saldo={self.saldo}, cuenta_corriente={self.cuenta_corriente})"

# Caso de uso corregido (ejecuta sin errores)
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

bob.agregar_dinero(50)              # Bob -> 100
bob.transferir_dinero(alicia, 80)   # Bob envía 80 a Alicia
alicia.retirar_dinero(50)           # Alicia retira 50

print(alicia)
print(bob)

# Explicación: ahora el emisor llama a transferir_dinero(destino, cantidad) y ajusto el caso de uso para que no falle.


# 37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras ,
# reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentro
# de la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene
# que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene
# que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra
# eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un
# número de argumentos variable según la opción indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto

def contar_palabras(texto):
    palabras = texto.split()
    diccionario = {}
    for p in palabras:
        diccionario[p] = diccionario.get(p, 0) + 1
    return diccionario

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    palabras_filtradas = [p for p in palabras if p != palabra]
    return " ".join(palabras_filtradas)

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        raise ValueError("Opción no válida. Usa 'contar', 'reemplazar' o 'eliminar'.")

# Caso de uso con un texto de fútbol
texto = "el levante juega contra el valencia y el levante quiere ganar"
print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "levante", "barcelona"))
print(procesar_texto(texto, "eliminar", "valencia"))

# Explicación: defino funciones separadas para contar, reemplazar y eliminar, y en procesar_texto llamo a la que toca según la opción.

# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.

def momento_del_dia_por_hora(hora):
    if not 0 <= hora <= 23:
        raise ValueError("La hora debe estar entre 0 y 23.")
    if 6 <= hora < 12:
        return "mañana"
    elif 12 <= hora < 20:
        return "tarde"
    else:
        return "noche"

def momento_del_dia():
    try:
        hora = int(input("Introduce la hora (0-23): "))
        print(f"Es de {momento_del_dia_por_hora(hora)}.")
    except ValueError as e:
        print("Error:", e)

# Si quieres que se ejecute siempre:
# momento_del_dia()

# Explicación: separo la lógica en una función pura y la función con input solo imprime el resultado.

# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente

def calificacion_texto(nota):
    if not 0 <= nota <= 100:
        raise ValueError("La calificación debe estar entre 0 y 100.")
    if nota <= 69:
        return "insuficiente"
    elif nota <= 79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"

def calificacion_alumno():
    try:
        nota = int(input("Introduce la calificación del alumno (0-100): "))
        print(calificacion_texto(nota))
    except ValueError as e:
        print("Error:", e)

# Si quieres que se ejecute siempre:
# calificacion_alumno()

# Explicación: creo una función pura que devuelve el texto y otra con input que la usa y muestra el resultado.

# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o
# "triangulo" ) y datos (una tupla con los datos necesarios para calcular el área de la figura).

import math

def calcular_area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        (radio,) = datos
        return math.pi * radio**2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        return "Figura no válida"

print(calcular_area("rectangulo", (5, 10)))
print(calcular_area("circulo", (7,)))
print(calcular_area("triangulo", (6, 4)))

# Explicación: según la figura selecciono la fórmula correcta usando los valores de la tupla datos.

# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el
# monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo
# siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor
# a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu
# programa de Python.

def compra_con_descuento():
    try:
        precio = float(input("Introduce el precio original del artículo: "))
        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
        if tiene_cupon in ("sí", "si"):
            descuento = float(input("Introduce el valor del cupón: "))
            if descuento > 0:
                precio_final = max(precio - descuento, 0)
                print("El precio final con descuento es:", precio_final)
            else:
                print("Cupón no válido, el precio final es:", precio)
        else:
            print("El precio final es:", precio)
    except ValueError:
        print("Error: introduce valores numéricos válidos.")


compra_con_descuento()

# Explicación: pido el precio, pregunto si hay cupón, si lo hay resto el descuento si es válido y muestro el precio final.




