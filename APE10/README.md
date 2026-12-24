<div align="center">

# Análisis y generación computacional de distribuciones de probabilidad

**APE 010 · Simulación · Semana 10 · Unidad 2**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.26%2B-013243?style=flat-square&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-1.11%2B-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8%2B-3776AB?style=flat-square)
![MVC](https://img.shields.io/badge/Arquitectura-MVC-635BFF?style=flat-square)

[Descripción](#1-descripción) · [Distribuciones](#3-distribuciones-implementadas) · [Arquitectura](#5-arquitectura) · [Ejecución](#6-instalación-y-ejecución) · [Resultados](#7-resultados) · [Conclusiones](#10-conclusiones)

</div>

---

## Resultados en breve

| Distribuciones | Muestras por distribución | Total de la corrida principal | Mayor error relativo |
| :---: | :---: | :---: | :---: |
| **9** | **10 000** | **90 000** | **1,58 %** |

Los errores relativos de media y varianza de la ejecución principal son inferiores al 2 %. Los resultados se reproducen con la configuración publicada; esto no constituye por sí solo una prueba formal de ajuste.

## Contenido

- [1. Descripción](#1-descripción)
- [2. Objetivos](#2-objetivos)
- [3. Distribuciones implementadas](#3-distribuciones-implementadas)
- [4. Fundamento matemático](#4-fundamento-matemático)
- [5. Arquitectura](#5-arquitectura)
- [6. Instalación y ejecución](#6-instalación-y-ejecución)
- [7. Resultados](#7-resultados)
- [8. Visualización de las distribuciones](#8-visualización-de-las-distribuciones)
- [9. Preguntas de control](#9-preguntas-de-control)
- [10. Conclusiones](#10-conclusiones)
- [11. Referencias y equipo](#11-referencias-y-equipo)

---

## 1. Descripción

Esta práctica implementa nueve distribuciones de probabilidad en Python para estudiar la generación de variables aleatorias y su aplicación al modelado y simulación de sistemas informáticos. El programa genera muestras reproducibles, calcula medidas estadísticas experimentales y las compara con sus valores teóricos.

La ejecución principal utiliza una estrategia común de transformación inversa (con variantes específicas según la distribución). Como complemento, se calcula la eficiencia del muestreo por aceptación-rechazo con propuesta uniforme para tres distribuciones continuas.

**Configuración de la práctica**

| Campo | Valor |
| --- | --- |
| Asignatura | Simulación |
| Unidad | U2 — Generación de números pseudoaleatorios y variables aleatorias |
| Práctica | Nro. 010 |
| Docente | Ing. José O. Guamán Q. |
| Fecha de la práctica | 3 y 4 de diciembre de 2026 |
| Lenguaje | Python |
| Semilla base | 42 |
| Muestras por distribución | 10 000 |

---

## 2. Objetivos

### Objetivo general

Analizar e implementar computacionalmente diferentes distribuciones de probabilidad mediante la generación de variables aleatorias, el cálculo de medidas estadísticas y la representación gráfica, para comprender su aplicación en el modelado y la simulación de sistemas reales.

### Objetivos específicos

- Implementar nueve distribuciones de probabilidad mediante Python.
- Calcular media, varianza y desviación estándar, tanto teóricas como experimentales.
- Representar histogramas y funciones de densidad o masa de probabilidad.
- Comparar resultados experimentales con los valores teóricos.
- Identificar aplicaciones de las distribuciones en problemas de Computación.

---

## 3. Distribuciones implementadas

Los parámetros se encuentran en [Model/Escenario/escenario.py](Model/Escenario/escenario.py). La tasa $\lambda$ no debe confundirse con la escala: para Gamma y Erlang la escala es $1/\lambda$.

| Distribución | Parámetros | Soporte | Aplicación informática posible |
| --- | --- | --- | --- |
| Uniforme | a = 0, b = 10 | [0, 10] | Retardos acotados sin preferencia por valores |
| Beta | α = 2, β = 5 | [0, 1] | Proporciones de utilización de recursos |
| Erlang | k = 3, λ = 0,5 | [0, ∞) | Tiempo de ejecución en tres etapas exponenciales |
| Triangular | a = 2, c = 5 (moda), b = 10 | [2, 10] | Tiempo estimado de una tarea con mínimo, máximo y moda |
| Exponencial | λ = 0,5 | [0, ∞) | Tiempo entre llegadas de solicitudes de un proceso de Poisson |
| Gamma | k = 2,5, λ = 0,5 | [0, ∞) | Duraciones positivas con asimetría |
| Poisson | λ = 4 | {0, 1, 2, …} | Número de peticiones por intervalo |
| Johnson SB | a = 0,5, b = 1 | (0, 1) | Proporciones de uso con asimetría flexible |
| Normal | μ = 10, σ = 1 | ℝ | Variaciones aproximadamente simétricas alrededor de una media |

> Las aplicaciones son ejemplos de modelado; su validez depende de que los supuestos de cada distribución sean adecuados al sistema estudiado.

### Métodos de generación realmente utilizados

| Distribución | Implementación |
| --- | --- |
| Uniforme | Transformación lineal de U(0, 1). |
| Beta | Cuantil `scipy.stats.beta.ppf`. |
| Erlang | Suma de k variables exponenciales obtenidas por transformación inversa. |
| Triangular | Inversa de la acumulada, definida por tramos. |
| Exponencial | Transformación logarítmica. |
| Gamma | Cuantil de SciPy para forma no entera; suma de exponenciales para forma entera. |
| Poisson | Inversión discreta por búsqueda en una tabla acumulada. |
| Johnson SB | Cuantil de `scipy.stats.johnsonsb`. |
| Normal | Cuantil `scipy.stats.norm.ppf`. |

---

## 4. Fundamento matemático

### 4.1. Transformación inversa

Si $U$ es uniforme en (0, 1), se obtiene una variable de la distribución objetivo mediante:

$$
X=F^{-1}(U)
$$

Para las distribuciones discretas se selecciona el menor valor cuyo acumulado sea mayor o igual a $U$.

Por ejemplo, para una distribución exponencial:

$$
X=-\frac{\ln(1-U)}{\lambda}
$$

En Erlang, el programa suma $k$ exponenciales así generadas. La estrategia [TInverseGenerator](Service/T_inverse_generator.py) utiliza `numpy.random.default_rng`, limita los uniformes al intervalo numérico seguro [10⁻¹², 1 − 10⁻¹²] y delega la transformación al objeto que representa la distribución.

### 4.2. Aceptación-rechazo

Para una densidad $f$ acotada en un intervalo $[a,b]$, el programa genera una propuesta uniforme y un valor auxiliar uniforme entre cero y $f_{\max}$. Se acepta la propuesta si el valor auxiliar es menor o igual a la densidad evaluada en ella.

$$
\eta_{\mathrm{exp}}=\frac{N_{\mathrm{aceptados}}}{N_{\mathrm{intentos}}}\times100\%
$$

Para una densidad que integra uno en todo el intervalo, la eficiencia teórica es:

$$
\eta_{\mathrm{teo}}=\frac{1}{(b-a)f_{\max}}\times100\%
$$

El máximo de la densidad se aproxima numéricamente sobre una malla de 200 001 puntos en el código publicado. El 50 % sirve como referencia comparativa; no es una eficiencia universal.

### 4.3. Medidas estadísticas

| Medida | Definición | Interpretación |
| --- | --- | --- |
| Media muestral | $\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$ | Centro de las observaciones |
| Varianza muestral | $s^2=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2$ | Dispersión cuadrática |
| Desviación estándar | $s=\sqrt{s^2}$ | Dispersión en las unidades originales |
| Error relativo | $\frac{\lvert v_{exp}-v_{teo}\rvert}{\lvert v_{teo}\rvert}\times 100\%$ | Diferencia respecto al valor teórico no nulo |

El servicio estadístico utiliza NumPy y aplica `ddof=1` para calcular la varianza y desviación estándar muestrales.

---

## 5. Arquitectura

El proyecto aplica **Modelo–Vista–Controlador (MVC)**, junto con los patrones Factory y Strategy para separar la construcción de distribuciones de su generación y análisis.

```mermaid
flowchart TD
    M[Main.py] --> E[Escenario: parámetros y semilla base]
    M --> C[SimulationController]
    E --> C
    C --> F[DistributionFactory]
    F --> D[Distribution: nueve implementaciones]
    C --> T[TInverseGenerator]
    D --> T
    T --> S[Muestras]
    C --> ST[StatisticsService]
    S --> ST
    D --> ST
    ST --> O[SimulationOutput]
    S --> O
    O --> V[ConsoleView: tabla comparativa]
    O --> G[GraphicsView: histogramas y funciones teóricas]
    M --> A[aceptacion_rechazo: tasas complementarias]
```

### Estructura del código

```text
APE10/
├── Controller/
│   └── controller.py
├── Factory/
│   └── distribution_factory.py
├── Model/
│   ├── distribution.py
│   ├── Escenario/
│   │   └── escenario.py
│   └── Distribuciones/
│       ├── uniforme.py
│       ├── beta.py
│       ├── erlang.py
│       ├── triangular.py
│       ├── exponencial.py
│       ├── gamma.py
│       ├── poisson.py
│       ├── johnson.py
│       └── normal.py
├── Service/
│   ├── generator_strategy.py
│   ├── T_inverse_generator.py
│   └── statistics_service.py
├── Views/
│   ├── console_view.py
│   └── graphics_view.py
├── .gitignore
├── Main.py
├── requirements.txt
└── README.md
```

| Componente | Responsabilidad |
| --- | --- |
| [Main.py](Main.py) | Inicia el escenario, ejecuta el controlador, imprime las tasas complementarias y abre las gráficas. |
| [Model/](Model/) | Contiene los parámetros, contratos y modelos matemáticos de las distribuciones. |
| [Factory/](Factory/) | Crea la distribución correspondiente al nombre y los parámetros. |
| [Service/](Service/) | Define la estrategia de generación y las operaciones estadísticas. |
| [Controller/](Controller/) | Coordina la generación y el análisis de las nueve distribuciones. |
| [Views/](Views/) | Presenta la tabla comparativa y las visualizaciones. |

---

## 6. Instalación y ejecución

### Herramientas y dependencias

| Dependencia | Versión mínima | Uso |
| --- | --- | --- |
| Python | 3.10 | Ejecución del código y anotaciones de tipo |
| NumPy | 1.26.0 | Generación pseudoaleatoria y operaciones numéricas |
| SciPy | 1.11.0 | Cuantiles, densidades y momentos teóricos |
| Matplotlib | 3.8.0 | Histogramas y visualización |
| Pandas | 2.1.0 | Dependencia declarada en requirements.txt (no utilizada por la ejecución principal revisada) |

Todos los comandos siguientes se ejecutan desde la carpeta `APE10`. Se recomienda Python 3.11 o 3.12 y un entorno virtual.

### 1. Clonar el repositorio

```bash
git clone https://github.com/MariaCVR/Potafolio_Simulacion_U2.git
cd Potafolio_Simulacion_U2/APE10
```

### 2. Crear el entorno virtual

<details open>
<summary>Linux (Ubuntu)</summary>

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
python Main.py
```

El programa no requiere un menú de entrada: imprime la tabla de resultados, las tasas complementarias de aceptación y abre las nueve figuras de Matplotlib.

### Reproducibilidad y configuración

El escenario predeterminado genera 10 000 muestras por distribución. El controlador usa una semilla diferente para cada distribución, calculada como `42 + idx`, con `idx` comenzando en cero. Así, las semillas de la corrida principal van de 42 a 50, en el orden declarado en el escenario.

Para modificar la configuración, editar [escenario.py](Model/Escenario/escenario.py). Las versiones de dependencias pueden influir en la reproducibilidad numérica; `requirements.txt` declara mínimos, no versiones exactas.

---

## 7. Resultados

### 7.1. Transformación inversa: tabla comparativa

Resultados obtenidos al ejecutar el código publicado con los parámetros originales. Coinciden, a la precisión mostrada, con la tabla principal del informe técnico.

T = teórico; E = experimental; n = 10 000 por distribución.

| Distribución | Media T | Media E | Var. T | Var. E | Desv. T | Desv. E | Error media | Error var. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Uniforme | 5,0000 | 4,9712 | 8,3333 | 8,3071 | 2,8868 | 2,8822 | 0,58 % | 0,31 % |
| Beta | 0,2857 | 0,2864 | 0,0255 | 0,0258 | 0,1597 | 0,1607 | 0,25 % | 1,17 % |
| Erlang | 6,0000 | 5,9917 | 12,0000 | 11,8101 | 3,4641 | 3,4366 | 0,14 % | **1,58 %** |
| Triangular | 5,6667 | 5,6619 | 2,7222 | 2,7016 | 1,6499 | 1,6436 | 0,08 % | 0,76 % |
| Exponencial | 2,0000 | 1,9857 | 4,0000 | 4,0108 | 2,0000 | 2,0027 | 0,72 % | 0,27 % |
| Gamma | 5,0000 | 5,0729 | 10,0000 | 10,0818 | 3,1623 | 3,1752 | **1,46 %** | 0,82 % |
| Poisson | 4,0000 | 4,0239 | 4,0000 | 3,9527 | 2,0000 | 1,9881 | 0,60 % | 1,18 % |
| Johnson SB | 0,3980 | 0,3971 | 0,0406 | 0,0405 | 0,2015 | 0,2013 | 0,23 % | 0,22 % |
| Normal | 10,0000 | 9,9992 | 1,0000 | 0,9862 | 1,0000 | 0,9931 | 0,01 % | 1,38 % |

**Interpretación:** Gamma presenta la mayor diferencia relativa de media (1,46 %); Erlang, la mayor diferencia relativa de varianza (1,58 %). La media experimental de Normal es 9,9992, próxima a 10. Los errores de la corrida son compatibles con la variabilidad de muestras finitas, pero no sustituyen una prueba de bondad de ajuste.

### 7.2. Aceptación-rechazo: versión publicada

El método `tasas_aceptacion()` en [Main.py](Main.py) ejecuta tres casos, usando una propuesta uniforme y una semilla inicial de 42. El generador se comparte de forma secuencial entre los tres casos.

| Distribución | Eficiencia teórica aproximada | Eficiencia experimental | Diferencia respecto a 50 % |
| --- | ---: | ---: | ---: |
| Triangular | 50,00 % | 49,92 % | −0,08 pp |
| Beta | 40,69 % | 40,52 % | −9,48 pp |
| Johnson SB | 55,78 % | 56,02 % | +6,02 pp |

El valor experimental es el número de muestras aceptadas dividido para el total de intentos. El procedimiento genera 10 000 aceptaciones por caso.

<details>
<summary><strong>Comparación con la ejecución complementaria del informe técnico</strong></summary>

El informe APE10 incluye otra ejecución complementaria, con una propuesta y envolvente que no coinciden con las del programa actual en GitHub. Se conservan sus cifras como referencia documental, sin atribuirlas al código publicado:

| Distribución | Tasa teórica del informe | Tasa experimental del informe |
| --- | ---: | ---: |
| Uniforme | 95,24 % | 95,18 % |
| Beta | 38,75 % | 38,77 % |
| Erlang | 26,27 % | 26,35 % |
| Triangular | 47,63 % | 47,70 % |
| Exponencial | 13,59 % | 13,72 % |
| Gamma | 25,76 % | 25,25 % |
| Poisson | No aplica | No aplica |
| Johnson SB | 50,00 % | 50,36 % |
| Normal | 23,87 % | 24,09 % |

La ejecución descrita en el informe emplea truncamiento de soportes infinitos y envolventes aproximadas; sus tasas no se reproducen con `python Main.py` en el estado revisado. El modelo Johnson también contiene un método separado `generar()` con propuesta Laplace, pero no es el utilizado por `Main.py`.

</details>

---

## 8. Visualización de las distribuciones

El módulo [GraphicsView](Views/graphics_view.py) construye una figura por distribución.

- **Continuas:** histogramas normalizados de 40 intervalos y curva de densidad teórica.
- **Poisson:** histograma de valores enteros con la función de masa de probabilidad teórica.
- **Línea azul discontinua:** media experimental.
- **Línea verde punteada:** media teórica.
- Cada figura incluye título, ejes, leyenda y cuadrícula.

Los histogramas permiten observar las formas acotadas de Uniforme, Beta, Triangular y Johnson SB, la asimetría de varias distribuciones positivas, la simetría aproximada de Normal y la naturaleza discreta de Poisson.

### Guardar las nueve gráficas (opcional)

La ejecución estándar abre las gráficas, pero no las guarda en disco. Para guardarlas sin modificar el código fuente puede ejecutarse lo siguiente desde `APE10`:

```bash
python -c "from Controller.controller import SimulationController; from Model.Escenario.escenario import Escenario; from Service.T_inverse_generator import TInverseGenerator; from Service.statistics_service import StatisticsService; from Views.graphics_view import GraphicsView; outputs = SimulationController(Escenario(), TInverseGenerator(), StatisticsService()).run(); GraphicsView().render(outputs, save_dir='graficas', show=False)"
```

Se generarán nueve PNG dentro de `graficas/`. Esta carpeta está excluida por el `.gitignore` actual; por ello, las imágenes no se enlazan como archivos publicados en este README.

---

## 9. Preguntas de control

<details>
<summary>1. ¿Cuál es la diferencia entre densidad y distribución acumulada?</summary>

La densidad describe la distribución de probabilidad de una variable continua; la acumulada expresa la probabilidad de obtener un valor menor o igual a x: $F(x)=P(X\le x)$.

</details>

<details>
<summary>2. ¿Qué representa la esperanza matemática?</summary>

El promedio teórico esperado a largo plazo al repetir el experimento.

</details>

<details>
<summary>3. ¿Qué información proporciona la varianza?</summary>

Cuantifica la dispersión cuadrática de los valores alrededor de su media.

</details>

<details>
<summary>4. ¿Cuál es la diferencia entre una variable discreta y una continua?</summary>

La discreta toma valores contables; la continua puede tomar valores en un intervalo.

</details>

<details>
<summary>5. ¿Qué diferencia existe entre la media teórica y la experimental?</summary>

La teórica se obtiene del modelo y sus parámetros; la experimental se calcula a partir de las observaciones.

</details>

<details>
<summary>6. ¿Por qué los resultados experimentales no coinciden exactamente con la teoría?</summary>

Por la variabilidad propia de una muestra aleatoria finita.

</details>

<details>
<summary>7. ¿Qué ocurre al aumentar el número de muestras?</summary>

En general disminuye la variabilidad de las estimaciones, aunque no se garantiza menor error en cada corrida individual.

</details>

<details>
<summary>8. ¿Cuándo puede utilizarse Poisson en Computación?</summary>

Para modelar conteos de solicitudes, paquetes o fallos por intervalo, si los supuestos de tasa constante e independencia son razonables.

</details>

<details>
<summary>9. ¿Qué ventajas ofrece la distribución normal?</summary>

Permite representar variaciones simétricas alrededor de una media y cuantificar su dispersión mediante la desviación estándar.

</details>

<details>
<summary>10. ¿Por qué no se puede utilizar cualquier distribución para cualquier fenómeno?</summary>

Cada distribución tiene soportes y supuestos distintos. Poisson representa conteos y Beta proporciones, por ejemplo.

</details>

---

## 10. Conclusiones

- La generación de 90 000 observaciones en la corrida principal permitió contrastar las medidas experimentales de las nueve distribuciones con sus valores teóricos; los errores relativos de media y varianza fueron inferiores al 2 %.
- La estrategia de generación común y los modelos específicos permiten trabajar con distribuciones continuas y discretas.
- El complemento de aceptación-rechazo confirma que la eficiencia depende de la densidad, la propuesta y la envolvente elegidas; no existe una tasa universal del 50 %.
- La representación gráfica ayuda a seleccionar distribuciones según la naturaleza del fenómeno informático, sin constituir una prueba formal de ajuste.
- La semilla base y la arquitectura modular facilitan la reproducibilidad y mantienen coherentes los datos de consola y las gráficas.

---

## 11. Referencias y equipo

**Fuente académica:** Guía de Actividades Práctico-Experimentales Nro. 010, materiales de la semana 10 e informe técnico de la práctica «Análisis y generación computacional de distribuciones de probabilidad», Universidad Nacional de Loja, 2026.

**Integrantes del informe:**

- María del Cisne Valarezo Román
- Richard Ariel Chamba Santin
- Fernando Sebastian Patiño Diaz
- Francis Josue Valdiviezo Jimenez
- Emilio Josue Flores Gallardo
- Odalis Camila Rosillo Gaona

**Docente:** Ing. José O. Guamán Q.

[Repositorio del portafolio](https://github.com/MariaCVR/Potafolio_Simulacion_U2)

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#análisis-y-generación-computacional-de-distribuciones-de-probabilidad)

</div>

