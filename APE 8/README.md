<div align="center">

# Generación de variables aleatorias mediante el método de Transformada Inversa

**APE 008 · Simulación · Semana 8 · Unidad 2**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Python](https://img.shields.io/badge/Python-3.10--3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.2.6-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.2.3-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10.3-3776AB?style=flat-square)
![Tests](https://img.shields.io/badge/Pruebas-unittest-635BFF?style=flat-square)

[Descripción](#1-descripción) · [Fundamento](#3-fundamento-matemático) · [Arquitectura](#4-arquitectura) · [Ejecución](#5-instalación-y-ejecución) · [Resultados](#6-resultados) · [Conclusiones](#10-conclusiones)

</div>

---

## Resultados en breve

| Muestras uniformes | Tasas evaluadas | Error relativo de la media | Error relativo de la varianza |
| :---: | :---: | :---: | :---: |
| **10 000** | **λ = 0,5 · 1 · 2** | **0,61 %** | **1,62 %** |

Los valores corresponden a la semilla 42. La cercanía con la teoría no constituye por sí sola una prueba formal de bondad de ajuste.

## Contenido

- [1. Descripción](#1-descripción)
- [2. Objetivos](#2-objetivos)
- [3. Fundamento matemático](#3-fundamento-matemático)
- [4. Arquitectura](#4-arquitectura)
- [5. Instalación y ejecución](#5-instalación-y-ejecución)
- [6. Resultados](#6-resultados)
- [7. Visualización](#7-visualización)
- [8. Pruebas](#8-pruebas)
- [9. Preguntas de repaso](#9-preguntas-de-repaso)
- [10. Conclusiones](#10-conclusiones)
- [11. Referencias y autoría](#11-referencias-y-autoría)

---

## 1. Descripción

Esta práctica genera 10 000 números pseudoaleatorios uniformes y los convierte en variables aleatorias **exponenciales** mediante el método de la Transformada Inversa. La misma muestra uniforme se transforma con tres tasas distintas para aislar el efecto de λ. El programa compara la media y la varianza experimentales con las teóricas, dibuja histogramas y exporta los datos a CSV.

**Configuración de la práctica**

| Campo | Valor |
| --- | --- |
| Asignatura | Simulación |
| Unidad | U2 — Generación de números pseudoaleatorios y variables aleatorias |
| Práctica | Nro. 008 |
| Docente | Ing. José O. Guamán Q. |
| Lenguaje | Python |
| Semilla predeterminada | 42 |
| Tamaño de muestra | 10 000 |
| Tasas | 0,5 · 1,0 · 2,0 |

---

## 2. Objetivos

### Objetivo general

Implementar el método de la Transformada Inversa para generar variables aleatorias exponenciales y contrastar su comportamiento con el modelo teórico.

### Objetivos específicos

- Generar una muestra uniforme reproducible en el intervalo abierto (0, 1).
- Aplicar la inversa de la función de distribución acumulada exponencial.
- Comparar densidades, medias y varianzas experimentales con sus valores teóricos.
- Analizar el efecto de la tasa λ sobre la distribución.

---

## 3. Fundamento matemático

### 3.1. Transformada Inversa

Si $U$ es uniforme en (0, 1) y $F_X$ es la función de distribución acumulada buscada:

$$
X=F_X^{-1}(U)
$$

Para una acumulada continua y estrictamente creciente en su soporte se cumple:

$$
P(X\le x)=P(U\le F_X(x))=F_X(x)
$$

### 3.2. Distribución exponencial

Para $\lambda>0$ y $x\ge 0$:

$$
f(x)=\lambda e^{-\lambda x} \qquad F(x)=1-e^{-\lambda x}
$$

Al igualar $F(x)=U$ y despejar $x$:

$$
X=-\frac{\ln(1-U)}{\lambda}
$$

El código usa `np.log1p(-u)`, que conserva la precisión cuando $u$ está cerca de cero. El generador de NumPy produce valores en [0, 1), por lo que los ceros que aparezcan se vuelven a muestrear.

### 3.3. Medidas estadísticas

| Medida | Teórica | Experimental |
| --- | --- | --- |
| Media | $1/\lambda$ | $\bar{x}=\frac{1}{N}\sum x_i$ |
| Varianza | $1/\lambda^2$ | $\frac{1}{N}\sum (x_i-\bar{x})^2$ |

La varianza experimental usa `ddof=0` (divisor $N$), porque describe la dispersión de los datos generados.

$$
\text{Error relativo}=\frac{\lvert v_{exp}-v_{teo}\rvert}{\lvert v_{teo}\rvert}\times 100\%
$$

---

## 4. Arquitectura

El proyecto separa la generación, el análisis y la visualización en módulos independientes, coordinados por `main.py`.

```mermaid
flowchart TD
    M[main.py: semilla y opciones] --> U[generar_uniformes]
    U --> T[transformar_exponencial]
    T --> E[comparar_exponencial]
    U --> G[graficas.py]
    T --> G
    E --> C[comparacion_estadistica.csv]
    T --> D[muestras_generadas.csv]
    G --> P[Tres gráficas PNG]
```

### Estructura del código

```text
APE 8/
├── simulacion/
│   ├── __init__.py
│   ├── distribuciones.py
│   ├── estadisticas.py
│   └── graficas.py
├── tests/
│   ├── test_distribuciones.py
│   ├── test_estadisticas.py
│   └── test_ejecucion.py
├── resultados/
│   ├── histograma_uniforme.png
│   ├── histograma_exponencial.png
│   ├── comparacion_lambda.png
│   ├── comparacion_estadistica.csv
│   └── muestras_generadas.csv
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

| Componente | Responsabilidad |
| --- | --- |
| [main.py](main.py) | Ejecuta las cinco actividades, imprime los resultados y exporta los CSV. |
| [distribuciones.py](simulacion/distribuciones.py) | Genera los uniformes, valida λ y aplica la transformación. |
| [estadisticas.py](simulacion/estadisticas.py) | Calcula media, varianza y errores. |
| [graficas.py](simulacion/graficas.py) | Construye y guarda los histogramas. |
| [tests/](tests/) | Verifica los cálculos y la ejecución completa. |

---

## 5. Instalación y ejecución

Se requiere Git y Python 3.10 a 3.13 con `venv` y `pip`. Las versiones de las dependencias están fijadas en [requirements.txt](requirements.txt).

### 1. Clonar el repositorio

```bash
git clone https://github.com/MariaCVR/Potafolio_Simulacion_U2.git
cd "Potafolio_Simulacion_U2/APE 8"
```

### 2. Crear el entorno virtual

<details open>
<summary>Linux (Ubuntu / Debian)</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

</details>

<details>
<summary>Windows (PowerShell)</summary>

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

</details>

### 3. Ejecutar la simulación

```bash
python main.py                  # semilla 42
python main.py --semilla 2026   # otra muestra reproducible
python main.py --mostrar        # además abre las gráficas
```

La opción `--mostrar` requiere Tk y una sesión gráfica (en Ubuntu: `sudo apt install python3-tk`). Sin ella, las gráficas solo se guardan en disco.

Cada ejecución **reemplaza** los archivos de `resultados/`. Los publicados corresponden a la semilla 42.

---

## 6. Resultados

### 6.1. Muestra uniforme

| Medida | Teórica | Experimental |
| --- | ---: | ---: |
| Media | 0,500000 | 0,497122 |
| Varianza | 0,083333 | 0,083063 |

### 6.2. Primeras transformaciones

| i | U | X (λ = 0,5) | X (λ = 1) | X (λ = 2) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0,773956 | 2,974052 | 1,487026 | 0,743513 |
| 2 | 0,438878 | 1,155635 | 0,577818 | 0,288909 |
| 3 | 0,858598 | 3,912296 | 1,956148 | 0,978074 |
| 4 | 0,697368 | 2,390476 | 1,195238 | 0,597619 |
| 5 | 0,094177 | 0,197823 | 0,098912 | 0,049456 |

### 6.3. Comparación por tasa

| λ | Media T | Media E | Var. T | Var. E | Error media | Error var. |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,5 | 2,000000 | 1,987719 | 4,000000 | 4,064723 | 0,61 % | 1,62 % |
| 1,0 | 1,000000 | 0,993859 | 1,000000 | 1,016181 | 0,61 % | 1,62 % |
| 2,0 | 0,500000 | 0,496930 | 0,250000 | 0,254045 | 0,61 % | 1,62 % |

**Interpretación:** al duplicar λ, cada valor y la media se reducen a la mitad, y la varianza a la cuarta parte. Los errores relativos coinciden porque las tres muestras provienen de los mismos uniformes: la muestra y su referencia teórica se escalan por el mismo factor.

**Archivos de datos:** [comparacion_estadistica.csv](resultados/comparacion_estadistica.csv) · [muestras_generadas.csv](resultados/muestras_generadas.csv)

---

## 7. Visualización

### Distribución uniforme

![Histograma uniforme junto a la densidad teórica](resultados/histograma_uniforme.png)

Las barras fluctúan alrededor de la densidad teórica, igual a 1.

### Distribución exponencial (λ = 0,5)

![Histograma exponencial con la densidad teórica](resultados/histograma_exponencial.png)

Las mayores densidades se concentran cerca de cero y decrecen siguiendo la curva teórica.

### Efecto de λ

![Comparación de histogramas para las tres tasas](resultados/comparacion_lambda.png)

Cuanto mayor es la tasa, más se concentra la distribución cerca de cero.

---

## 8. Pruebas

```bash
python -m unittest discover -s tests -v
```

El proyecto incluye **14 pruebas**, que verifican:

- Tamaño, intervalo abierto y reproducibilidad de la muestra.
- Cuantiles conocidos y precisión cerca de cero.
- Rechazo de tasas y uniformes inválidos.
- Cálculo de media, varianza y error relativo.
- Ejecución integral en una carpeta limpia y coherencia de PNG y CSV.

---

## 9. Preguntas de repaso

<details>
<summary>1. ¿En qué consiste el método de la Transformada Inversa?</summary>

En generar $U$ uniforme en (0, 1) y calcular $X=F^{-1}(U)$, donde $F$ es la acumulada de la distribución buscada.

</details>

<details>
<summary>2. ¿Por qué se parte de una distribución uniforme?</summary>

Porque la acumulada toma valores entre 0 y 1, y un uniforme asigna a cada subintervalo una probabilidad igual a su longitud.

</details>

<details>
<summary>3. ¿Qué representa λ?</summary>

La tasa de ocurrencia de eventos por unidad de tiempo. Su inverso, 1/λ, es el tiempo medio entre eventos.

</details>

<details>
<summary>4. ¿Qué ocurre al aumentar λ?</summary>

Disminuyen la media y la varianza, y los valores se concentran cerca de cero.

</details>

<details>
<summary>5. ¿Por qué los resultados no coinciden exactamente con la teoría?</summary>

Por la variabilidad propia de una muestra aleatoria finita.

</details>

<details>
<summary>6. ¿Dónde se aplica la distribución exponencial en Computación?</summary>

En el modelado de tiempos entre llegadas de solicitudes a un servidor o entre fallos, cuando se puede suponer una tasa constante e independencia.

</details>

<details>
<summary>7. ¿Qué limitación tiene el método?</summary>

Necesita invertir la función acumulada. Si no existe una expresión práctica, se recurre a inversión numérica u otros métodos, como aceptación-rechazo.

</details>

---

## 10. Conclusiones

- La Transformada Inversa permitió obtener muestras exponenciales a partir de uniformes con una sola operación por dato.
- Con la semilla 42, los errores relativos de media (0,61 %) y varianza (1,62 %) fueron bajos.
- Reutilizar la muestra uniforme permitió comprobar que λ actúa como un factor de escala.
- La semilla, las versiones fijadas y las pruebas automatizadas favorecen la reproducibilidad.

---

## 11. Referencias y autoría

**Fuente académica:** Guía de Actividades Práctico-Experimentales Nro. 008, asignatura Simulación, Universidad Nacional de Loja, 2026.

**Autora:** María del Cisne Valarezo Román

**Docente:** Ing. José O. Guamán Q.

[Repositorio del portafolio](https://github.com/MariaCVR/Potafolio_Simulacion_U2)

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#generación-de-variables-aleatorias-mediante-el-método-de-transformada-inversa)

</div>
