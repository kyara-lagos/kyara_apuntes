
#agregar
lista = []
lista.append("elemento")
lista.append("elemento")
lista.append("alemento")

print(lista)

#para eliminar
lista.pop(0)

print(lista)

#para buscar
indice = 0 
busqueda = input(" ingrese valos de la busqueda")
tamanio = len(lista)
while (indice < tamanio):
    if(lista[indice] == busqueda):
        print("existe el elemento")
    indice = indice +1

#para actualizar
lista[0] == "elemento nuevo "