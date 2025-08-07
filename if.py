a=int(input("Ingrese el primer numero: "))
b=int(input("Ingrese el segundo numero: "))
c=int(input("Ingrese la opercaion que desea realizar: 1.Suma,2.Resta,3.Multiplicacion,4.Division"))
if c == 1 :
    print(a+b)
elif c == 2:
    print(a-b)
elif c == 3:
    print(a*b)
else:
    print(a/b)