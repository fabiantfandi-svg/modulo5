lista = ["Suma","Resta", "Multiplicacion", "Division"]
a=int(input("Ingrese el primer numero: "))
b=int(input("Ingrese el segundo numero: "))
ingresar = int(input("Ingrese valor de referencia para operacion 1.Suma,2.Resta,3.Multiplicacion,4.Division: "))
if ingresar == lista[0]:
    print(a+b)
elif ingresar == lista[1]:
    print(a-b)
elif ingresar == lista[2]:
    print(a*b)
else :
    print(a/b)