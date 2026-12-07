def operaciones(numero1, numero2):
    print("suma:",numero1+numero2)
    print("resta:",numero1-numero2)
    print("multiplicacion:",numero1*numero2)
    print("division:",numero1/numero2)
try:
    numero1=float(input("Introduce el primer numero: "))
    numero2=float(input("Introduce el segundo numero: "))
    operaciones(numero1,numero2)
except ValueError:
    print("Error:Introduce solo numeros")
except ZeroDivisionError:
    print("Error:No se puede dividir entre cero")
else:
    print("Operaciones realizadas correctamente")
finally:
    print("FIN DEL PROGRAMA")