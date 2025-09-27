# 1. Declara variables con tu edad, nombre y una variables vive_guayaquil. Luego imprime un mensaje con ellas.
# Instruccion: Usa variables y la funcion print()
# Escriba el codigo aqui:

mi_edad = 20
mi_nombre = "Victor Cuesta"
vive_guayaquil = True

if vive_guayaquil:
    print("Mi nombre es " + mi_nombre + ", tengo " + str(mi_edad) + " años y vivo en Guayaquil")
else:
    print('no vivo en guayaquil')

# 2. Declara variables con tu peso (kg) y altura (m). Calcula el indice de masa corporal (IMC).
# Formula: IMC = peso / (altura ** 2)
# Instruccion: Usa operadores aritmeticos y la funcion print()
# Escriba el codigo aqui:

'''peso = 84
altura = 1.70
imc = peso / (altura ** 2)
print(f'Mi IMC es: {imc:.2f}')'''
# --- FUNCIONES DE STRING ---

texto = "Python es divertido"

# 3. Cuenta la cantidad de caracteres en el texto
# Instruccion: Usa la funcion len()
# Escriba el codigo aqui:
cant_palabras = len(texto)
print(cant_palabras)

# 4. Encuentra la posicion de la palabra "divertido"
# Instruccion: Usa el metodo find()
# Escriba el codigo aqui:
print('Posicion de divertido', texto.find('divertido'))   #el metodo find se usa despues del string o variable de tipo string


# 5. Reemplaza la palabra "divertido" por "poderoso"
# Instruccion: Usa el metodo replace()
# Escriba el codigo aqui:

print(texto.replace('divertido', 'poderoso'))  #el metodo replace es .replace('palabra a buscar', 'palabra nueva')

# 6. Cuenta cuantas veces aparece la letra "o"
# Instruccion: Usa el metodo count()
# Escriba el codigo aqui:
print(texto)
print(texto.count('o'))

# 7. Convierte todo el texto a mayusculas y minusculas
# Instruccion: Usa los metodos upper() y lower()  en Python existen funciones y metodos, las funciones sirven para multiples variables mientras que los metodos son propios de un tipo de dato
#las funciones van antes de la variable, mientras que los metodos van .despues de las variables
# Escriba el codigo aqui:

print(texto.upper())
print(texto.lower())

# 8. Defina variable nombre, y variable apellido
nombre= 'Victor'
apellido= 'Cuesta'

print(f'{nombre} {apellido}')

#print(nombre.title())
# 9. ¿Qué pasa si suman nombre y apellido?
print(nombre + apellido)

# 10. Cree una variable nueva llamada nombre_completo que concatene (Junte) el nombre y el apellido. E imprimala en pantalla.
nombre_completo = (nombre + ' ' + apellido.upper())
print(nombre_completo)
# --- LISTAS ---

# 11. Crea una lista de frutas y muestra la lista
# Instruccion: Usa una lista con varios strings y la funcion print()
# Escriba el codigo aqui:

frutas = ['manzana', 'peras', 'piña', 'melon', 'sandia']
print(frutas)

# 12. Accede al primer y ultimo elemento de la lista
# Instruccion: Usa indices positivos y negativos
# Escriba el codigo aqui:
#el metodo append es un metodo inplace es decir que muta los tipos de dato de una lista
print(frutas[-1])


# 13. Agrega una nueva fruta a la lista
# Instruccion: Usa el metodo append()
# Escriba el codigo aqui:

frutas.append('uva')
print(frutas)

# 14. Muestra cuantos elementos hay en la lista
# Instruccion: Usa la funcion len()
# Escriba el codigo aqui:

print(len(frutas))

# --- INPUT DEL USUARIO ---

# 12. Pide al usuario su nombre, edad, peso y altura, y calcula el IMC
# Formula: IMC = peso / (altura ** 2)
# Instruccion: Usa input(), conversion de datos con int() y float(), y operadores aritmeticos
# Imprima el resultado
# Escriba el codigo aqui:


nombre = input("Ingrese su nombre: ")
edad = input("Ingrese su edad: ")
if edad.isdigit() == True:
    edad=int(edad)
else:
    edad = input("Ingrese su edad: ")
    
peso = float(input("Ingrese su peso en Kg: "))
altura = float(input("Ingrese la altura en metros: "))

IMC = peso / (altura ** 2)

print(f'Nombre: {nombre}    Edad: {edad}    IMC: {IMC:.2f}')


### A PARTIR DE AQUI ES OPCIONAL
## Challenge 1:
# Escriba un codigo que genere las iniciales de los nombre de ejemplo. 
nombre_ch1 = "Robert Denilson Moreno Carrillo" #Output: "R.D.M.C"
nombre_ch2 = "Daniel Jose Bazurto Cedeno" #Output: "D.J.B.C"
# Si sabe For, no lo puede usar c: El nombre siempre tendra 2 nombres y 2 apellidos
'''
nombre_sep = nombre_ch1.split(' ')
iniciales = '.'.join(palabra[0] for palabra in nombre_sep)
print(iniciales)
'''
nombre_sep = nombre_ch1.split(' ')
nombre_sep[0]
nombre_sep[0][0]

nombre_sep[1]
nombre_sep[1][0]

nombre_sep[2]
nombre_sep[2][0]

nombre_sep[3]
nombre_sep[3][0]

print(
nombre_sep[0][0]+'.'+
nombre_sep[1][0]+'.'+
nombre_sep[2][0]+'.'+
nombre_sep[3][0])
## Challenge 2:
# Si el IMC es mayor a 30 según la OMS se considera obesidad. Imprima un mensaje si el IMC indica que hay obesidad. 
# Escriba el codigo aqui:

if IMC>30:
    print('Tiene Obecidad')
else:
    print('No tiene Obecidad')