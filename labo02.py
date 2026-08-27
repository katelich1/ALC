<<<<<<< HEAD
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def pointsGrid(esquinas):
    # crear 10 lineas horizontales
    [w1, z1] = np.meshgrid(np.linspace(esquinas[0,0], esquinas[1,0], 46),
                        np.linspace(esquinas[0,1], esquinas[1,1], 10))

    [w2, z2] = np.meshgrid(np.linspace(esquinas[0,0], esquinas[1,0], 10),
                        np.linspace(esquinas[0,1], esquinas[1,1], 46))

    w = np.concatenate((w1.reshape(1,-1),w2.reshape(1,-1)),1)
    z = np.concatenate((z1.reshape(1,-1),z2.reshape(1,-1)),1)
    wz = np.concatenate((w,z))
                         
    return wz

def proyectarPts(T, wz):
    assert(T.shape == (2,2)) # chequeo de matriz 2x2
    assert(T.shape[1] == wz.shape[0]) # multiplicacion matricial valida   
    xy = T @ wz
    return xy
         
def vistform(T, wz, titulo=''):
    # transformar los puntos de entrada usando T
    xy = proyectarPts(T, wz)
    if xy is None:
        print('No fue implementada correctamente la proyeccion de coordenadas')
        return
    # calcular los limites para ambos plots
    minlim = np.min(np.concatenate((wz, xy), 1), axis=1)
    maxlim = np.max(np.concatenate((wz, xy), 1), axis=1)

    bump = [np.max(((maxlim[0] - minlim[0]) * 0.05, 0.1)),
            np.max(((maxlim[1] - minlim[1]) * 0.05, 0.1))]
    limits = [[minlim[0]-bump[0], maxlim[0]+bump[0]],
               [minlim[1]-bump[1], maxlim[1]+bump[1]]]             

    fig, (ax1, ax2) = plt.subplots(1, 2)         
    fig.suptitle(titulo)
    grid_plot(ax1, wz, limits, 'w', 'z')    
    grid_plot(ax2, xy, limits, 'x', 'y')    

def grid_plot(ax, ab, limits, a_label, b_label):
    ax.plot(ab[0,:], ab[1,:], '.')
    ax.set(aspect='equal',
           xlim=limits[0], ylim=limits[1],
           xlabel=a_label, ylabel=b_label)


def main():
    print('Ejecutar el programa')
    # generar el tipo de transformacion dando valores a la matriz T
    T = pd.read_csv('T.csv', header=None).values
    corners = np.array([[0,0],[100,100]])
    # corners = np.array([[-100,-100],[100,100]]) array con valores positivos y negativos
    wz = pointsGrid(corners)
    vistform(T, wz, 'Deformar coordenadas')
    # ej2
    a=2
    b=3
    T = np.array([[a,0],[0,b]])
    # T_inv = np.array([[1/a, 0],[0,1/b]]) 
    e1=[1,0]
    e2=[0,1]
    canonico = np.vstack((e1,e2))
    punto_arbitrario = np.random.random((2,1)) # un punto de R2
    # coordenadas circunferencia centrada en (50,50) y radio 10
    theta = np.linspace(0,2*np.pi,100) #angeulos de 0 a 2pi
    x = 50 + 10*np.cos(theta)
    y = 50 + 10*np.sin(theta)
    circulo = np.vstack((x,y))
    vistform(T, canonico, "Deformar canónico")
    vistform(T, punto_arbitrario, "Deformar random")
    vistform(T, circulo, "Deformar circunferencia")
    # ej3
    #a 
    # T = np.array([[1,c],[d,1]])
    # T_inv : 1 / det(T) * (np.array[[d,-b],[-c,a]]) 
    # = 1 / (1-cd) * np.array([[1,-c],[-d,1]])
    #b
    a = 1
    d = 1
    c = 0
    # b
    for i in range(4): # con esto queda x = w + bz, y = z, la coordenada vertical NO cambia
    # Si b=0 -> x = w no hay deformacion. A >b -> >desplazamiento a derecha
    # en z=0 tengo x=w, por lo tanto la linea del piso z=0 no se deforma
        b = np.random.random()
        T = np.array([[a,b],[c,d]])
        vistform(T, wz, f"c = 0 y b = {b:.4f}")
    # c
    for i in range(4): # x= w + bz , y = bw + z, se modifican ambas coordenadas
        b = np.random.random()
        c = b
        T = np.array([[a,b],[c,d]])
        vistform(T, wz, f"c = b = {b:.4f}")


if __name__ == "__main__":
    main()

# MODULO ALC
def rota(theta):
    return np.array([[np.cos(theta),-np.sin(theta)],
                 [np.sin(theta),np.cos(theta)]])
def escala(s):
    return np.diag(s)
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
    v_homo = np.append(v,1)
    w = afin(theta,s,b)@v_homo
    return w[0:2]
=======
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def pointsGrid(esquinas):
    # crear 10 lineas horizontales
    [w1, z1] = np.meshgrid(np.linspace(esquinas[0,0], esquinas[1,0], 46),
                        np.linspace(esquinas[0,1], esquinas[1,1], 10))

    [w2, z2] = np.meshgrid(np.linspace(esquinas[0,0], esquinas[1,0], 10),
                        np.linspace(esquinas[0,1], esquinas[1,1], 46))

    w = np.concatenate((w1.reshape(1,-1),w2.reshape(1,-1)),1)
    z = np.concatenate((z1.reshape(1,-1),z2.reshape(1,-1)),1)
    wz = np.concatenate((w,z))
                         
    return wz

def proyectarPts(T, wz):
    assert(T.shape == (2,2)) # chequeo de matriz 2x2
    assert(T.shape[1] == wz.shape[0]) # multiplicacion matricial valida   
    xy = T @ wz
    return xy
         
def vistform(T, wz, titulo=''):
    # transformar los puntos de entrada usando T
    xy = proyectarPts(T, wz)
    if xy is None:
        print('No fue implementada correctamente la proyeccion de coordenadas')
        return
    # calcular los limites para ambos plots
    minlim = np.min(np.concatenate((wz, xy), 1), axis=1)
    maxlim = np.max(np.concatenate((wz, xy), 1), axis=1)

    bump = [np.max(((maxlim[0] - minlim[0]) * 0.05, 0.1)),
            np.max(((maxlim[1] - minlim[1]) * 0.05, 0.1))]
    limits = [[minlim[0]-bump[0], maxlim[0]+bump[0]],
               [minlim[1]-bump[1], maxlim[1]+bump[1]]]             

    fig, (ax1, ax2) = plt.subplots(1, 2)         
    fig.suptitle(titulo)
    grid_plot(ax1, wz, limits, 'w', 'z')    
    grid_plot(ax2, xy, limits, 'x', 'y')    

def grid_plot(ax, ab, limits, a_label, b_label):
    ax.plot(ab[0,:], ab[1,:], '.')
    ax.set(aspect='equal',
           xlim=limits[0], ylim=limits[1],
           xlabel=a_label, ylabel=b_label)


def main():
    print('Ejecutar el programa')
    # generar el tipo de transformacion dando valores a la matriz T
    T = pd.read_csv('T.csv', header=None).values
    corners = np.array([[0,0],[100,100]])
    # corners = np.array([[-100,-100],[100,100]]) array con valores positivos y negativos
    wz = pointsGrid(corners)
    vistform(T, wz, 'Deformar coordenadas')
    # ej2
    a=2
    b=3
    T = np.array([[a,0],[0,b]])
    # T_inv = np.array([[1/a, 0],[0,1/b]]) 
    e1=[1,0]
    e2=[0,1]
    canonico = np.vstack((e1,e2))
    punto_arbitrario = np.random.random((2,1)) # un punto de R2
    # coordenadas circunferencia centrada en (50,50) y radio 10
    theta = np.linspace(0,2*np.pi,100) #angeulos de 0 a 2pi
    x = 50 + 10*np.cos(theta)
    y = 50 + 10*np.sin(theta)
    circulo = np.vstack((x,y))
    vistform(T, canonico, "Deformar canónico")
    vistform(T, punto_arbitrario, "Deformar random")
    vistform(T, circulo, "Deformar circunferencia")
    # ej3
    #a 
    # T = np.array([[1,c],[d,1]])
    # T_inv : 1 / det(T) * (np.array[[d,-b],[-c,a]]) 
    # = 1 / (1-cd) * np.array([[1,-c],[-d,1]])
    #b
    a = 1
    d = 1
    c = 0
    # b
    for i in range(4): # con esto queda x = w + bz, y = z, la coordenada vertical NO cambia
    # Si b=0 -> x = w no hay deformacion. A >b -> >desplazamiento a derecha
    # en z=0 tengo x=w, por lo tanto la linea del piso z=0 no se deforma
        b = np.random.random()
        T = np.array([[a,b],[c,d]])
        vistform(T, wz, f"c = 0 y b = {b:.4f}")
    # c
    for i in range(4): # x= w + bz , y = bw + z, se modifican ambas coordenadas
        b = np.random.random()
        c = b
        T = np.array([[a,b],[c,d]])
        vistform(T, wz, f"c = b = {b:.4f}")


if __name__ == "__main__":
    main()

>>>>>>> ed4654a1b81e6b1658dde195cc1b6f90c6009691
