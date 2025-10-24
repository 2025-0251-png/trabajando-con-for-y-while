
#tabla de multiplicar

numero = int(input("ingrese el numero para la tabla de multiplicar \n"))

for i in range(1,11):
    resultado = i * numero 
    print (f"\n {numero} x {i} = {resultado}")