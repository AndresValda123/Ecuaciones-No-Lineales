# Programa: Ecuaciones No Lineales

Este programa permite resolver **ecuaciones no lineales** usando cuatro métodos numéricos:

* Bisección
* Falsa Posición
* Punto Fijo
* Newton-Raphson

El programa además genera un **archivo con la raíz encontrada** y un **gráfico de la función** con la raíz marcada.

---

## **IMPORTANTE**

* Este código fue diseñado en Linux (ArchLinux).
* En Windows u otras distribuciones, verifique las rutas de los archivos y modifíquelas si es necesario.
* En el archivo `Funcionamiento_Ecuaciones_No_Lineales.mp4` se muestra una demostración del uso del programa.

---

## **Requisitos**

Python 3 y las siguientes librerías:

```bash
pip install numpy sympy matplotlib pandas
```

---

## **Uso del programa**

### **Paso 1: Preparar el archivo `funcion.csv`**

* Ingrese la función a resolver en la columna `funcion` respetando la sintaxis de Python.
* **Si se usará el método de punto fijo**, ingrese la ecuación x = g(x) en la columna `funcion2`.

**Ejemplo de `funcion.csv`:**

| funcion      | funcion2  |
| ------------ | --------- |
| (x-4)\*(x-9) | (x+36)/10 |

---

### **Paso 2: Ubicación del archivo**

* Ejecute el programa desde la carpeta donde está `funcion.csv`.
* Si desea ejecutarlo desde otra ubicación, modifique la línea en el código:

```python
df = pd.read_csv("funcion.csv")
```

agregando la ruta completa del archivo.

---

### **Paso 3: Ejecutar el programa**

* Ejecute el archivo Python:

```bash
python3 ecuaciones_no_lineales.py
```

* Se mostrará un **menú interactivo**:

```
1: Bisección
2: Falsa Posición
3: Punto Fijo
4: Newton-Raphson
```

* Seleccione el método deseado y proporcione los parámetros solicitados:

  * Intervalo \[a,b] para Bisección o Falsa Posición
  * Punto inicial x0 para Punto Fijo o Newton-Raphson
  * Error deseado (tolerancia)

---

### **Paso 4: Resultados**

* El programa mostrará en terminal la **raíz encontrada**.
* Se generará un **gráfico de la función** f(x) mostrando la raíz marcada.

---

### **Paso 5: Archivos generados**

1. `raiz_encontrada.txt` → contiene la raíz encontrada.
2. `grafico_funcion.png` → contiene la gráfica de la función con la raíz marcada.

---

### **Notas adicionales**

* Para métodos que requieren derivadas (Newton-Raphson), el programa verifica que la derivada no sea cero.
* Para el método de Punto Fijo, el programa advierte si |g'(x)| ≥ 1, ya que puede no converger.

---# Ecuaciones-No-Lineales
