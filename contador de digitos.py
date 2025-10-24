
#contador de digitos

numero = int(input("ingrese un numero entero"))


contador = 0

while numero > 0:
    numero //= 10
    contador += 1

print("el numero tiene", contador,"digitos")