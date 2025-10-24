
#factorial de un numero

n = float(input("ingrese un numero"))

f = 1

while n > 0:
    f = f * n
    n = n -1

print("el factorial es:", f)