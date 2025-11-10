#1. Variables y Tipos de Datos
##Crea una variable llamada nombre_empresa y asígnale el valor "TechSolutions".
nombre_empresa="TechSolutions"

##Crea una variable llamada año_fundacion y asígnale el valor 2010.
año_fundacion=2010

##Imprime el tipo de dato de ambas variables.
print("La variable nombre_empresa es un dato",type(nombre_empresa))
print("La variable año_fundacion es un dato",type(año_fundacion))
print("---------------------------------------------------")



#2. Estructuras de Control:
#o Escribe un programa que pida al usuario ingresar un número y determine si es positivo, negativo o cero.
nu_usu=-1
if nu_usu > 0:
    print("El numero introducido: ",nu_usu,"es Positivo")
elif nu_usu < 0:
    print("El numero introducido: ",nu_usu,"es Negativo")
else:
    print("El numero introducido es 0")

#o Crea un bucle for que imprima los números del 1 al 10.
for numero in range(10):
    print(numero+1)
print("---------------------------------------------------")


#3. Funciones:
#o Define una función llamada calcular_iva que tome como parámetro el precio de un producto y devuelva el precio con el IVA (21%) incluido.
def calcular_iva(precio_producto,iva):
    return (precio_producto * iva) /100

#o Llama a la función con un precio de 100 y muestra el resultado.
print("Precio de 100 con iva =",calcular_iva(100,21))
print("---------------------------------------------------")


#4. Listas y Diccionarios:
#o Crea una lista llamada empleados con los nombres "Ana", "Carlos", "María" y "Luis".
lista_nombres=["Ana", "Carlos", "Maria" , "Luis"]
print(lista_nombres)

#o Añade un nuevo empleado llamado "Pedro" a la lista.
lista_nombres.append("Pedro")
print(lista_nombres)

#o Crea un diccionario llamado info_empleado con las claves nombre, edad y departamento, y asígnales valores correspondientes.
dicc_info_empleado={"nombre":"Birhan", "edad":24 , "departamento":"Recursos Humanos"}

#o Imprime el valor asociado a la clave departamento.
print(dicc_info_empleado.values())
print("---------------------------------------------------")



#Parte 2: Repaso de ejercicios complejos
#5. Programación Orientada a Objetos:
#o Define una clase llamada Producto con los atributos nombre, precio y cantidad.
class Producto():
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
#o Crea un método llamado calcular_total que devuelva el precio total del producto (precio * cantidad).
    def calcular_total(self):
        operacion= self.precio * self.cantidad
        return operacion
    
#o Crea métodos para aumentar/disminuir la cantidad.
    def aumentar_cantidad(self, cantidad_aumentar):
        self.cantidad += cantidad_aumentar

    def disminuir_cantidad(self, cantidad_disminuir):
        if (cantidad_disminuir <= self.cantidad):
            self.cantidad -= cantidad_disminuir
        else:
            print("No se puede disminuir más de la cantidad disponible")

#o Crea una instancia de la clase Producto y llama al método calcular_total.
produ1 = Producto("Laptop", 800, 5)
total = produ1.calcular_total()
print("El precio total del producto es:", total)
#o Crea una instancia de la clase Producto y llama al método aumentar_cantidad.
produ2 = Producto("Smartphone", 500, 10)
produ2.aumentar_cantidad(5)
print("La nueva cantidad del producto es:", produ2.cantidad)
#o Crea una instancia de la clase Producto y llama al método disminuir_cantidad.
produ3 = Producto("Tablet", 300, 8)
produ3.disminuir_cantidad(3)
print("La nueva cantidad del producto es:", produ3.cantidad)
print("---------------------------------------------------")


#6. Manejo de Archivos:
#o Crea un archivo de texto llamado empleados.txt y escribe en él los nombres de los empleados de la lista empleados.
with open("empleados.txt", "w") as archivo:
    for empleado in lista_nombres:
        archivo.write(empleado + "\n")

#o Lee el archivo empleados.txt e imprime su contenido.
with open("empleados.txt", "r") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo empleados.txt:")
    print(contenido)

#o Lee un archivo CSV que contenga datos de productos (nombre, precio,cantidad) y crea una lista de objetos Producto a partir de esos datos.
import csv
# Creamos una lista vacía para guardar los objetos Producto
lista_productos = []
# Abrimos el archivo CSV en modo lectura
with open("productos.csv", "r", encoding="utf-8") as archivo_csv:
    lecor = csv.reader(archivo_csv) # Especificamos el delimitador ;
    # Saltamos la fila de encabezado        
    next(lecor) 
    # Creamos un objeto Producto para cada fila en el archivo CSV
    for fila in lecor:
        producto = Producto(fila[0], float(fila[1]), int(fila[2]))
        lista_productos.append(producto)

# Mostramos el contenido de la lista de productos
print("Lista de productos desde el archivo CSV:")
for producto in lista_productos:
    print(f"Nombre: {producto.nombre}, Precio: {producto.precio}, Cantidad: {producto.cantidad}")
    