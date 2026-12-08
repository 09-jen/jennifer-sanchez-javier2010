#Definir texto base con {}
plantilla = "|nombre|{}|edad|{}|peso|{:.2f}"
nombre ="jenny"
edad =16
peso =54.04
expresion =plantilla.format(nombre, edad, peso)
print(expresion)
