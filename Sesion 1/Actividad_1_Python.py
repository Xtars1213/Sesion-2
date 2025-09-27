#Actividad 1

##Crea un programa que solicite el nombre al usuario y que cuente los caracteres del nombre. Imprime los resultados
 
#nombreUser = input("Ingrese su nombre: ")
#print(f'su nombre es: {nombreUser}')
#caracteres_del_nombre = (len(nombreUser))

#print(caracteres_del_nombre)

'''
Ejercicio 2: Analizando una Frase

Crear la Variable Principal:
Crea una variable llamada frase_inspiradora.
Asígnale el siguiente texto: "Cada error es solo un paso más cerca de la solución correcta."
Calcular el Número de Palabras:
Calcula cuántas palabras contiene la frase_inspiradora.
Guarda el resultado en una variable llamada numero_de_palabras.
Pista: Necesitarás usar el método .split() y luego la función len().
Encontrar la Posición de una Palabra:
Encuentra la posición (el índice) donde comienza la palabra "solución".
Guarda este número en una variable llamada posicion_solucion.
Pista: Usa el método .find() sobre la frase.
Mostrar los Resultados:
Imprime todos los resultados en la consola de una manera ordenada y fácil de leer.
'''
frase_inspiradora = "Cada error es solo un paso más cerca de la solución correcta."
numero_de_palabras = len(frase_inspiradora.split())
print(numero_de_palabras)
posicion_solucion = frase_inspiradora.find('solución')
print(f'el indice de la palabra solucion es: {posicion_solucion}')


#Ejercicio 3: Conteo

#Define una variable texto con la frase: "El perro es un animal leal. El perro es el mejor amigo del hombre."Usa count() para contar cuántas veces aparece la palabra "perro" en el texto.
 

 

#Ejercicio 4:
'''
Define las Variables Iniciales:
Crea una variable dinero_total y asígnale el valor 50.
Crea una variable precio_articulo y asígnale el valor 8.
Realiza los Cálculos:
Calcula la cantidad de artículos: Crea una variable cantidad_posible y usa la división entera (//) para determinar cuántos artículos completos puedes comprar con tu dinero_total.
Calcula el costo total: Crea una variable costo_total y usa la multiplicación (*) para saber cuánto gastarías en total por la cantidad_posible de artículos.
Calcula el dinero sobrante: Crea una variable dinero_sobrante y usa el módulo (%) para averiguar cuánto dinero te quedará después de la compra.
Muestra los Resultados:
Imprime los resultados de forma clara y ordenada para que se vea como en el siguiente ejemplo.
'''

 
"""
Ejercicio 5:

Define las Variables Iniciales:
Crea una variable minutos_tarea_1 y asígnale 75.

Crea una variable minutos_tarea_2 y asígnale 45.

Realiza los Cálculos:
Calcula el total de minutos: Crea una variable total_minutos y usa la suma (+) para combinar el tiempo de ambas tareas.

Calcula las horas completas: Crea una variable horas y usa la división entera (//) para convertir el total_minutos a horas. (Recuerda que una hora tiene 60 minutos).

Calcula los minutos restantes: Crea una variable minutos_restantes y usa el módulo (%) para encontrar los minutos que sobran después de calcular las horas completas.

Muestra los Resultados: Imprime el tiempo total en minutos y su equivalencia en horas y minutos.
 
"""
 
 
 
 
 
'''
 Ejercicio 6:

Define las Variables Iniciales:
invitados_totales = 113

invitados_cancelaron = 10

capacidad_por_mesa = 8

Realiza los Cálculos:
Calcula los asistentes reales: Crea una variable invitados_asistentes y usa la resta (-) para obtener el número final de invitados.
Calcula las mesas llenas: Crea una variable mesas_llenas y usa la división entera (//) para saber cuántas mesas estarán completamente ocupadas.
Calcula las personas en la última mesa: Crea una variable personas_ultima_mesa y usa el módulo (%) para determinar cuántos invitados sobrantes habrá para la última mesa.
Muestra los Resultados:
Imprime un resumen claro de la organización de las mesas.'''