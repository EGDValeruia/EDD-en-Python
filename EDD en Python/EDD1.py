#13/04/2026
lista=["Pera","Manzana","Uvas"] #Esto es lista []

lista.append("Naranja") #Añadir
#lista.remove("Uvas") Remover uvas
lista[1]= "Mango" # Actualizar, cambia el de la Pos 1
#lista.sort() Ordena los datos por orden alfabetica, igual con numeros
print(lista)

#Tuplas, guardar mas de un dato, son inmutables

Mitupla:tuple=("Nombre","Apellido","Alias","Edad") #()
Mitupla= tuple(sorted(Mitupla)) #cambiar tipo de dato, tupla forzada
print(type(Mitupla)) #Imprimir que tipo de dato es

#Sets, {} Estructura NO ordenada, sin posibilidad de duplicar datos

miset= {"Nombre","Apellido","Alias","Edad"} 
miset.add("Hola")
#miset.remove("Alias")
#miset=sorted(my_set) NO SE PUEDE ORDENAR!!!
print(miset) #revuelto

#Diccionario

midiccionario: dict = {
    "Nombre":"Juan",
    "Apellido":"Parra",
    "Edad":"20"}
midiccionario["Email"]="arroba@gmail.com" #Insercion
midiccionario["Edad"]="35" #Actualizar
#del midiccionario["Nombre"] Eliminar
midiccionario = dict(sorted(midiccionario.items())) #Transformar y ordenar
print(midiccionario)
#print(midiccionario["Nombre"]) acceder por claves
