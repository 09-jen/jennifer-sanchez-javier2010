def aplicar_operaciones(numeros, operacion):
    resultados=[]
    for numero in numeros:
        resultados.append(operacion(numero))
    return resultados
def cuadrado(numero): 
    return numero ** 2 
print (aplicar_operaciones([2,3,4], cuadrado))