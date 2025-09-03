import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

"""
Definir La Función A Resolver
"""
df=pd.read_csv("funcion.csv")
f_str=df["funcion"].iloc[0]
g_str=df["funcion2"].iloc[0]
x=sp.symbols("x")
f=sp.sympify(f_str)
g=sp.sympify(g_str)
f_deriv1=sp.diff(f,x)
f_deriv2=sp.diff(f,x,2)
g_deriv1 = sp.diff(g,x)
f = sp.lambdify(x,f, "numpy")
g = sp.lambdify(x,g, "numpy")
f_deriv1 = sp.lambdify(x,f_deriv1, "numpy")
g_deriv1 = sp.lambdify(x,g_deriv1, "numpy")
f_deriv2 = sp.lambdify(x,f_deriv2, "numpy")
"""
Codigo Para Las Funciones De Cada Metodo Numerico
"""
def punto_fijo(a,error):
    x0=a;x1=g(x0)
    if abs(g_deriv1(x0))>=1:
        print("Advertencia: |g'(x0)| >= 1. El método de punto fijo puede no converger.")
        return
    errori=abs(x1-x0)
    while errori>error:
        if abs(g_deriv1(x0))>=1:
            print("Advertencia: |g'(x0)| >= 1. El método de punto fijo puede no converger.")
            return
        x0=x1
        x1=g(x0)
        errori=abs(x1-x0)
    print(f"La raiz de su ecuación es r={x1}")
    return x1
def falsa_posicion(a,b,error):
    if f(a)*f(b)>0:
        print("No se encuentra solución en ese intervalo, seleccione otro")
        return

    xi=a;xs=b
    x1=(f(xs)*xi-f(xi)*xs)/(f(xs)-f(xi))
    errori=abs(x1-xi)
    while errori>error:
        if f(x1)*f(xi) <0:
            xs=x1
        else:
            xi=x1
        x1_new=(f(xs) * xi - f(xi) * xs) / (f(xs) - f(xi))
        errori=abs(x1_new-x1)
        x1=x1_new
    print(f"La raiz de f(x) es r={x1}")
    return x1
def biseccion(a,b,error):
    if f(a)*f(b)<0:
        x0=a
        x1=(a+b)/2
        errori=abs(x1-x0)
        while errori>error:
            if f(x0)*f(x1)<0:
                b=x1
            else:
                a=x1
            x0=a
            x1=(a+b)/2
            errori=abs(x0-x1)
            
        print(f"La raiz de f(x) es r={x1}")
        return x1    
    else:
        print("NO se encuentra una solución entre ese intervalo, ingrese otro intervalo")
        return
def newton(x0,error):
    if f_deriv1(x0)==0:
        print(f"No se puede aplicar el método de Newton en x0 = {x0} porque la derivada es cero.")
        return
    x1=x0-(f(x0)/f_deriv1(x0))
    errori=abs(x1-x0)
    while (errori>error):
        if f_deriv1(x0)==0:
            print(f"No se puede aplicar el método de Newton en x0 = {x0} porque la derivada es cero.")
            return
        x0=x1            
        x1=x0-(f(x0)/f_deriv1(x0))
        errori=abs(x1-x0)
        
    print(f"La raiz de f(x) es r= {x1}")
    return x1
"""
Codigo Para Desplegar Un Menu Y Elegir Un Metodo Numerico
"""
def menu():
    raiz = None
    print("Ecuaciones No Lineales")
    print(f"La ecuación que se ingresó es f(x)={f_str}")
    print("Seleccione el metodo de su preferencia para hallar una raiz")
    print("1:Bisección")
    print("2:Falsa Posición")
    print("3:Punto Fijo")
    print("4:Metodo de Newton-Rhapson")
    caso = int(input("Seleccione Su Metodo Numerico: "))
    error = float(input("Ingrese El Error Con El Cual Desea Trabajar: "))
    if caso == 1:
        print("Seleccionaste El Metodo de la Biseccion")
        a=float(input("Ingrese Su Limite Inferior: "))
        b=float(input("Ingrese Su Limite Superior: " ))
        raiz=biseccion(a,b,error)
    elif caso == 2:
        print("Seleccionaste El Metodo de Falsa Posición")
        a=float(input("Ingrese Su Limite Inferior: "))
        b=float(input("Ingrese Su Limite Superior: " ))
        raiz=falsa_posicion(a,b,error)  

    elif caso == 3:    
        print("Seleccionaste el Metodo del Punto Fijo")
        print(f"La ecuacion x=g(x) que seleccionó es: x={g_str}")
        a=float(input("Ingrese Un punto a estudiar donde crea que halla solución: "))
        raiz=punto_fijo(a,error)
    elif caso ==4:
        print("Seleccionaste el Metodo de Newton-Rhapson")
        x0=float(input("Ingrese un punto para analizar: "))
        raiz=newton(x0,error)
    else:
        print("Seleccione un caso de los disponibles (1-4)")
        return
    return raiz
"""
Funcion grafica f(x)
"""
def graficar(raiz):
    x = np.linspace(-10,10,200)
    y = f(x)
    plt.plot(x,y,label=f"f(x)={f_str}")
    
    # Dibujar la raíz como un punto rojo
    plt.scatter(raiz, f(raiz), color="red", zorder=5, label=f"raíz ≈ {raiz:.5f}")  
    plt.axhline(0, color="black", linewidth=0.8)  # eje x
    plt.axvline(raiz, color="gray", linestyle="--", linewidth=0.8)  # línea vertical en la raíz
    plt.title("y=f(x)")
    plt.xlabel("Eje x")
    plt.ylabel("Eje y")
    plt.grid(True)
    plt.legend()
    # Guardar la gráfica en un archivo de imagen
    plt.savefig("grafico_funcion.png", dpi=300, bbox_inches="tight")
    # Guardar la raíz en un archivo de texto
    with open("raiz_encontrada.txt", "w") as file:
        file.write(f"Raíz encontrada: {raiz}\n")
    plt.show()

raiz=menu()
graficar(raiz)