n = int(input("Digíte al número que desea llegar usando la secuencia Fibocci: "))
if n != int and n < 0:
    print ("Digíte un número válido")
else:
    a = 0 #primer numero fibonacci
    b = 1 # segundo numero fibonacci
    contador = 0
while contador < n :
    print (a, end=" ")
    sumar = a + b
    a = b
    b = sumar
    contador +=1
