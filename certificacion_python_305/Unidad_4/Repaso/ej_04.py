def convertir(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Dato inválido")
    else:
        print(cm / 100)
convertir("250")
convertir("dos")
