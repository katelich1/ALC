import numpy as np
#ej1
print(float(0.1))
print(format(0.1,' .20f'))
x=0.1+0.1+0.1
y=0.3
print(x==y)
print(format(x))
print(format(y))
#%%
#ej2
# el problema es que a SIEMPRE es distintoa  0.1 entonces nunca sale del while
# a=1.0
# while a!=0.1:
#     print(a)
#     a=a-0.1
# print('fin')
#solucion:
a=1.0
#ponemos una tolerancia de aproximacion
while abs(a-0.1)>0.000001:
    print(a)
    a-=0.1
print('fin')
#%%
#ej3
a=0.3 #esto NO puede representarse de manera exacta con una cant finita de bits en sist binario --> se guarda como algo muy CERCANO a 0.3
b=0.25 #esto es 1/4, 4 es potencia de 2 asi que 1/4 se puede representar perfecto en binario
# en ESTE caso da bien la suma y mal la resta, pero NO es una regla gral.
print(a+b) #resultado esperado (redondea bien aunque internamente no es exacto 0.55, puede ser 0.55000000000004)
print(a-b) #no es el resultado esperado (redondea a 0.04999999999999 , esto depende de la aprox y redondeo que use, internamente da algo como 0.050000000004)
#python representa float con sist binario (base 2)
# 0.25 en base 2 (originalmente en base 10) es:
# 0.25=2^(-2) -> 0.25(base 10) = 0.01 (base 2) pues = 0x2^(-1) + 1x2^(-2) = 0 + 0.25 = 0.25
# ahora 0.01(base 2) = 1.0x2^(-2) -> notacion cientifica binaria (movemos la coma hasta tener un unico 1 antes de la coma)
# por lo tanto mantisa =1.0(base 2) y exponente = -2
# i.e: 0.25 = 1.0(base 2)x^(-2)

# PROBLEMA DEL 0.3
# Para convertir una fracción decimal a binario, podemos ir multiplicándola por 2 y tomando la parte entera.
# el problema es que termina un num binario periodico porque siempre nos queda una fraccion: 0.3(base 10)=0.01001100110011...etc (base 2)
# tampoco se puede escribir con una mantisa finita
# bits infinitos -> mantisa infinita
#%%
#ej4


def esCuadrada(A):
    f,c=A.shape
    return f==c
def traspuesta(A):
    f,c=A.shape
    B=np.zeros((c,f), dtype=A.dtype)
    i=0
    while i<c:
        for j in range(0,f,1):
            B[i,j]=A[j,i]
        i+=1
    return B
def esSimetrica(A):
    if esCuadrada(A):
        B=traspuesta(A)
        f,c=A.shape
        i=0
        while i<f:
            for j in range(0,c,1):
                if A[i,j]!=B[i,j]:
                    return False
            i+=1
        return True
    else: 
        return False
    
# MODULO ALC
def error(x,y):
    x_aprox=np.float64(x)
    y_aprox=np.float64(y)
    error=abs(x_aprox-y_aprox)
    return error
def error_relativo(x,y):
    x_aprox=np.float64(x)
    y_aprox=np.float64(y)
    res=abs(x_aprox-y_aprox)/abs(x_aprox)
    return res
def matricesIguales(A,B):
    if (A.shape!=B.shape) or (A.ndim!=B.ndim):
        return False
    f,c = A.shape
    for i in range (f):
        for j in range (c):
            if (abs(A[i,j])<10**-8 and abs(B[i,j])<10**-8):
                diferencia = error(A[i,j],B[i,j])
            else:
                diferencia = error_relativo(A[i,j],B[i,j])
            if diferencia>(10**-8):
                return False
    return True
    
