<div align="center">

# Generación de variables aleatorias mediante aceptación-rechazo de Von Neumann

**APE 009 · Simulación · Semana 9 · Unidad 2**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3776AB?style=flat-square)

[Descripción](#1-descripción) · [Método](#2-fundamento-matemático) · [Ejecución](#4-instalación-y-ejecución) · [Resultados](#5-resultados) · [Conclusiones](#7-conclusiones)

</div>

---

## Resultados en breve

| Eficiencia 2x | Eficiencia 3x² | Propuesta alternativa | Pruebas |
| :---: | :---: | :---: | :---: |
| **50,05 %** | **33,21 %** | **74,46 %** | **17 aprobadas** |

Semilla 42, N = 10 000 candidatos.

---

## 1. Descripción

Implementa el método de aceptación-rechazo para las densidades objetivo f(x) = 2x y f(x) = 3x² en [0, 1], con 1 000, 5 000 y 10 000 candidatos. Además compara dos distribuciones propuestas y valida las muestras con medidas estadísticas y la prueba de Kolmogórov-Smirnov.

## 2. Fundamento matemático

Se genera $X$ con densidad $g$ y $U$ uniforme en (0, 1). Se acepta $X$ si:

$$
U\le\frac{f(X)}{M\,g(X)},\qquad f(x)\le M\,g(x)
$$

La eficiencia teórica es $1/M$ y la experimental $N_A/N_G\times100\%$.

| Caso | M | Criterio | Eficiencia teórica |
| --- | --- | --- | --- |
| f = 2x, g = 1 | 2 | U ≤ X | 50 % |
| f = 3x², g = 1 | 3 | U ≤ X² | 33,33 % |
| f = 2x, g = 0,5 + x | 4/3 | U ≤ 1,5X / (0,5 + X) | 75 % |

## 3. Arquitectura

```mermaid
flowchart LR
    M[main.py] --> E[experimentos.py]
    D[distribuciones.py] --> E
    E --> A[aceptacion_rechazo.py]
    E --> S[estadisticas.py]
    E --> G[graficas.py]
    E --> R[resultados: CSV y JSON]
    G --> P[resultados: PNG]
```

| Componente | Responsabilidad |
| --- | --- |
| [main.py](main.py) | Punto de entrada y salida por consola. |
| [simulacion/](simulacion/) | Densidades, algoritmo, estadísticas, experimentos y gráficas. |
| [tests/](tests/) | 17 pruebas automatizadas. |
| [resultados/](resultados/) | Tablas, muestras, configuración y gráficas. |

## 4. Instalación y ejecución

```bash
git clone https://github.com/MariaCVR/Potafolio_Simulacion_U2.git
cd "Potafolio_Simulacion_U2/APE 9"
```

<details open>
<summary>Windows (PowerShell)</summary>

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

</details>

<details>
<summary>Linux</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

</details>

```bash
python main.py                                # semilla 42
python main.py --semilla 2026 --salida otra   # otra muestra, otra carpeta
python main.py --mostrar                      # abre las gráficas (requiere Tk)
python -m unittest discover -s tests -v       # pruebas
```

## 5. Resultados

### 5.1. f(x) = 2x

| N | Aceptados | Rechazados | Eficiencia | Diferencia (pp) |
| --- | --- | --- | --- | --- |
| 1 000 | 504 | 496 | 50,40 % | 0,40 |
| 5 000 | 2 520 | 2 480 | 50,40 % | 0,40 |
| 10 000 | 5 005 | 4 995 | 50,05 % | 0,05 |

![Histograma y curva de 2x](resultados/histograma_distribucion_principal.png)

![Aceptados y rechazados de 2x](resultados/aceptados_rechazados_principal.png)

### 5.2. f(x) = 3x²

| N | Aceptados | Rechazados | Eficiencia | Diferencia (pp) |
| --- | --- | --- | --- | --- |
| 1 000 | 360 | 640 | 36,00 % | 2,67 |
| 5 000 | 1 670 | 3 330 | 33,40 % | 0,07 |
| 10 000 | 3 321 | 6 679 | 33,21 % | 0,12 |

![Histograma y curva de 3x²](resultados/histograma_distribucion_complementaria.png)

![Aceptados y rechazados de 3x²](resultados/aceptados_rechazados_complementaria.png)

![Comparación de eficiencias](resultados/comparacion_eficiencias.png)

### 5.3. Influencia de la propuesta (N = 10 000)

| Propuesta | M | Aceptados | Rechazados | Experimental | Teórica |
| --- | --- | --- | --- | --- | --- |
| Uniforme: g(x) = 1 | 2 | 4 955 | 5 045 | 49,55 % | 50 % |
| Alternativa: g(x) = 0,5 + x | 4/3 | 7 446 | 2 554 | 74,46 % | 75 % |

![Comparación de propuestas](resultados/comparacion_propuestas.png)

### 5.4. Validación estadística

| Caso · N | Media | Error | Varianza | Error | Valor p (KS) |
| --- | --- | --- | --- | --- | --- |
| 2x · 1 000 | 0,6677 | 0,15 % | 0,0544 | 2,16 % | 0,884 |
| 2x · 5 000 | 0,6703 | 0,55 % | 0,0557 | 0,32 % | 0,441 |
| 2x · 10 000 | 0,6696 | 0,45 % | 0,0548 | 1,41 % | 0,543 |
| 3x² · 1 000 | 0,7501 | 0,02 % | 0,0385 | 2,60 % | 0,456 |
| 3x² · 5 000 | 0,7453 | 0,62 % | 0,0367 | 2,02 % | 0,198 |
| 3x² · 10 000 | 0,7542 | 0,57 % | 0,0349 | 6,98 % | 0,058 |

## 6. Preguntas de control

<details>
<summary>1. ¿Cuál es el fundamento matemático del método de aceptación-rechazo de Von Neumann?</summary>

Se busca una densidad propuesta g y una constante M tales que f(x) ≤ M·g(x) en todo el soporte. Se genera X con densidad g y U uniforme en (0,1), y se acepta X si U ≤ f(X)/(M·g(X)). La probabilidad de aceptar un valor cercano a x es proporcional a g(x)·f(x)/(M·g(x)) = f(x)/M, por lo que los valores aceptados siguen la densidad f.

</details>

<details>
<summary>2. ¿Por qué es necesario utilizar una constante M?</summary>

Para que M·g(x) envuelva a f(x) y la razón f(x)/(M·g(x)) nunca supere 1, de modo que pueda usarse como probabilidad de aceptación. Si M fuera menor que el máximo de f/g, la muestra quedaría distorsionada.

</details>

<details>
<summary>3. ¿Qué representa la variable aleatoria uniforme U?</summary>

La prueba de decisión: U se compara con la razón de aceptación, así que cada candidato X se conserva con probabilidad f(X)/(M·g(X)).

</details>

<details>
<summary>4. ¿Por qué algunos candidatos son rechazados?</summary>

Porque la propuesta genera valores en proporciones distintas a las de f. El punto queda por encima de la curva de aceptación cuando U supera la razón, y ese exceso se descarta.

</details>

<details>
<summary>5. ¿Qué relación existe entre M y la eficiencia?</summary>

La probabilidad de aceptación es 1/M. Con M = 2 la eficiencia teórica es 50 %, con M = 3 es 33,33 % y con M = 4/3 es 75 %.

</details>

<details>
<summary>6. ¿Qué consecuencias tiene una propuesta muy diferente de la objetivo?</summary>

Se necesita una M grande, aumentan los rechazos y hay que generar más candidatos para obtener la misma cantidad de muestras.

</details>

<details>
<summary>7. ¿Qué sucede con la precisión al incrementar el número de muestras?</summary>

La variabilidad esperada de las estimaciones disminuye aproximadamente como 1/√N, aunque una corrida concreta puede no mejorar. Por ejemplo, el error de la varianza de 3x² fue de 2,02 % con N = 5 000 y de 6,98 % con N = 10 000.

</details>

<details>
<summary>8. ¿Cuándo conviene aceptación-rechazo en lugar de la transformada inversa?</summary>

Cuando la acumulada no se puede invertir fácilmente o no tiene forma cerrada, pero la densidad sí puede evaluarse y existe una propuesta con una envolvente razonable.

</details>

## 7. Conclusiones

- El método generó muestras acordes con f(x) = 2x y f(x) = 3x²: las medias experimentales difieren menos del 1 % de las teóricas.
- Con N = 10 000 las eficiencias fueron 50,05 % y 33,21 %, próximas a los valores teóricos 1/M.
- La propuesta g(x) = 0,5 + x redujo M de 2 a 4/3 y elevó la aceptación de 49,55 % a 74,46 %; a cambio, generar cada candidato requiere calcular una raíz cuadrada.
- En la prueba de Kolmogórov-Smirnov, la muestra de la propuesta alternativa obtuvo p = 0,033, menor que 0,05; el resto superó ese nivel. Es un solo resultado entre ocho pruebas y con una sola semilla, por lo que convendría repetirlo con otras semillas antes de sacar conclusiones.

## 8. Referencias y autoría

Guía de Actividades Práctico-Experimentales Nro. 009, Simulación, Universidad Nacional de Loja, 2026; y diapositivas de la semana 9.

**Autora:** María del Cisne Valarezo Román  
**Docente:** Ing. José O. Guamán Q.
