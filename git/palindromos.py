texto = input("ingrese la palabra que desea comparar: ")
#limpiar
limpio = texto.replace(" ", "").lower()
#para invertir el texto
invertido = ""

#ciclo para determinar si es o no palindromo
for x in range (len(limpio)-1, -1, -1):
    invertido = invertido + limpio [x]

if limpio == invertido:
    print (texto, "Si es un palindromo")
else:
    print (texto, "No es palindromo")