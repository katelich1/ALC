# importamos numpy?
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

# dos for es mucho tiempo de ejecucion, convenia mas hacer A-B y ahi ver la diferencia
# def matricesIguales(A,B):
#     if (A.shape!=B.shape) or (A.ndim!=B.ndim):
#         return False
#     f,c = A.shape
#     for i in range (f):
#         for j in range (c):
#             if (abs(A[i,j])<10**-8 and abs(B[i,j])<10**-8):
#                 diferencia = error(A[i,j],B[i,j])
#             else:
#                 diferencia = error_relativo(A[i,j],B[i,j])
#             if diferencia>(10**-8):
#                 return False
#     return True
def matricesIguales(A,B):
    if (A.shape!=B.shape) or (A.ndim!=B.ndim):
        return False
    f,c = A.shape
    for i in range (f):
        for j in range(c):
            if np.isclose(A[i,j],B[i,j]) == False:
                return False
    return True
    
# MODULO ALC
def rota(theta):
    return np.array([[np.cos(theta),-np.sin(theta)],
                 [np.sin(theta),np.cos(theta)]])
def escala(s):
    f = len(s)
    A = np.zeros((f,f))
    for i in range(f):
        A[i,i]=s[i] 
    return A
def rota_y_escala(theta,s):
    T1 = rota(theta)
    T2 = escala(s)
    return T2@T1 
def afin(theta,s,b):
    T=rota_y_escala(theta,s)
    #matriz 2x2, quiero una 3x3 -> matriz aumentada, b en la ultima columna y la ultima fila [0,0,1]
    res = np.zeros((3,3))
    res[0:2,0:2]=T
    res[0:2,2]=b
    res[2]=[0,0,1]  
    return res
def trans_afin(v,theta,s,b):
    n=len(v)
    v_homo = np.ones(n+1)
    for i in range(n):
        v_homo[i] = v[i]
    w = afin(theta,s,b)@v_homo
    return w[0:2]
