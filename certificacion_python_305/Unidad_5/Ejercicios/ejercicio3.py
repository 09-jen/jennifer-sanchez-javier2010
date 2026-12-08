import os 
carpeta= os.path.join("catalogo","reportes")
os.makedirs(carpeta, exist_ok=True)
ruta=os.path.join(carpeta,"mayo.csv")
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("productos, total\n")

nombre= os.path.basename(ruta)
base,extencion= os.path.splitext(nombre)
print("ruta absoluta", os.path.abspath(ruta))
print("nombre de la base", base, "|Extensión", extencion)
print("Archivo", os.path.isfile(ruta))
print("Carpeta", os.path.isdir(ruta))
print("carpeta padre", os.path.isdir(os.path.dirname(ruta)))
