def costo_envio(subtotal):
    #La promocion aplica desde 500 pesos 
    if subtotal >50:
        return 0 
    return 80
#casos justos por debajo y el limite 
print(costo_envio(499))
print(costo_envio(500))
