#Ejemplo con x crear un archivo nuevo, si el archivo ya existe 
#ya existe se genera un error 
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("hola alumna del 305\n")
        archivo.write("no me gusta programar \n")
    print("Archivo creado.")
except FileExistsError:
    print("El archivo ya existe.")
