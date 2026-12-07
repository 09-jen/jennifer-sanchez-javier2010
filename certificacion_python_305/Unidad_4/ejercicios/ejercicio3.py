texto=input("cuantos boletos nececitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados:{cantidad}")
except ValueError:
    print(f"escribe el numero entero")
print("Fin del registro")
