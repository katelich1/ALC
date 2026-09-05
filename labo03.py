# Tests L03-Normas
import numpy as np
import numpy.linalg as lng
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
#version usando funciones previas
def normaMatMC(A,q,p,Np):
    res=0
    n=len(A)
    Ys=[]
    Xs=[]
    best=[]
    for i in range(Np):
        xs = np.random.rand(n) 
        Xs.append(xs)
    Xs=normaliza(Xs,p)
    Ys = [A @ x for x in Xs]
    normas_Ys=[norma(y,q) for y in Ys]
    i_max = np.argmax(normas_Ys)
    res = normas_Ys[i_max]
    best= Xs[i_max] 
    return res,best
#version sin funciones aux
def normaMatMC_v2(A, q, p, Np):
    n = len(A)
    max_norm = -1
    best_x = None
    for i in range(Np):
        xs = np.random.rand(n) 
        xs = xs / norma(xs, p)   
        ys = A @ xs              
        val_q = norma(ys, q)     
        
        if val_q > max_norm:
            max_norm = val_q
            best_x = xs
            
    return max_norm, best_x

def normaExacta(A,p=[1,'inf']):
    res=None
    res1=0
    resinf=0
    f,c=A.shape
    modulo_A = abs(A)
    suma1=0
    suma_inf=0
    normas1=[]
    normas_inf=[]
    if isinstance(p,int):
        if p==1:
            for j in range (c):
                for i in range (f):
                    suma1+=modulo_A[i,j]
                normas1.append(suma1)
                suma1=0
            res=max(normas1)
    elif isinstance(p,str):
        if p=='inf':
            for i in range(f):
                for j in range(c):
                    suma_inf+=modulo_A[i,j]
                normas_inf.append(suma_inf)
                suma_inf=0
            res=max(normas_inf)
    else:
        if p[0]==1:
            for j in range (c):
                for i in range (f):
                    suma1+=modulo_A[i,j]
                normas1.append(suma1)
                suma1=0
            res1=max(normas1)
            for i in range(f):
                for j in range(c):
                    suma_inf+=modulo_A[i,j]
                normas_inf.append(suma_inf)
                suma_inf=0
            resinf=max(normas_inf)
            res=[res1,resinf]
    return res

def condMC(A,p,Np):
    A_inversa = lng.inv(A) 
    norma_A = normaMatMC(A,p,p,Np)[0]
    norma_inversa = normaMatMC(A_inversa,p,p,Np)[0]
    return (norma_A*norma_inversa)

def condExacta(A,p):
    norma_A = normaExacta(A,p)
    A_inversa = lng.inv(A)
    norma_inversa = normaExacta(A_inversa,p)
    return (norma_A*norma_inversa)
