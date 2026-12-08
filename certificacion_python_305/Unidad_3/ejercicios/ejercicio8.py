"""Eliminar un borrador y avisarsi  el archivo no existe"""
import os #Permite usar os.remove()
try:
    # Busca el archivo en la carpeta de trabajo e intenta eliminarlo
    os.remove("grupo_nuevo.txt")
except FileNotFoundError:
    #Si Python no encuentra el archivo, muestra este aviso
    print("EL ARCHIVO YA NO EXISTE")
