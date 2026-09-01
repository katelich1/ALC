# Tests L03-Normas
import numpy as np
def calcularAx(A,x):
    f,c=A.shape
    B=np.zeros((f,1), dtype=A.dtype)
    i=0
    acum=0
    while i<f:
        for j in range(0,c,1):
            acum+=A[i,j]*x[j,0]
        B[i,0]=acum
        acum=0
        i+=1
    return B

#modulo
def norma(x,p):
    res=0
    modulo_x=abs(x)
    if p!= "inf": 
        for i in modulo_x:
            res+= i**p
        res = res ** (1/p)
    else:
        res=max(modulo_x)
    return res
def normaliza(X,p):
    res=[]
    N=len(X)
    for i in range(N):
        res.append(X[i]/norma(X[i],p))
    return res
def normaMatMC(A,q,p,Np):
    res=0
    f,c = A.shape()
    Ys=[]
    for i in range(Np):
        xs = np.random.rand(c) 
        xs = normaliza(xs,p)
        ys = calcularAx(ys,xs)
        Ys.append(ys)
    Ys_normaq = normaliza(Ys,q)
    res = max(Ys_normaq)  
    return res