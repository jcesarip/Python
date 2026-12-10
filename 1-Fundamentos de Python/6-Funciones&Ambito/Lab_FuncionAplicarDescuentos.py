#En este laboratorio, escribirás una función que calcula el precio final de un elemento después de aplicar un descuento porcentual.

def apply_discount(price,discount):
    if not  isinstance(price,(float, int)):
        return('The price should be a number')
    if not isinstance(discount,(float, int)):
        return('The discount should be a number')
    elif price <= 0:
        return('The price should be greater than 0')
    elif discount < 0 or discount >100:
        return('The discount should be between 0 and 100')
    else:
        price = price - (price *(discount/100))
        return price

print(apply_discount (100,20)) #80
print(apply_discount (200,50)) #100
print(apply_discount (50,0)) #50
print(apply_discount (100,'B')) #The discount should be a number