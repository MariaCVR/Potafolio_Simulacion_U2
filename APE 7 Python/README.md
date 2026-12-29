<div align="center">

# Estimación del número π mediante el método Monte Carlo

**APE 007 · Simulación · Unidad 2**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.26%2B-013243?style=flat-square&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8%2B-3776AB?style=flat-square)
![Monte Carlo](https://img.shields.io/badge/Método-Monte%20Carlo-2E8B57?style=flat-square)
![MVC](https://img.shields.io/badge/Arquitectura-MVC-635BFF?style=flat-square)

[Descripción](#1-descripción) · [Fundamento matemático](#3-fundamento-matemático) · [Arquitectura](#5-arquitectura) · [Ejecución](#6-instalación-y-ejecución) · [Resultados](#7-resultados) · [Conclusiones](#10-conclusiones)

</div>

---

## Resultados en breve

| Elemento | Configuración |
| :---: | :---: |
| **Método** | Monte Carlo |
| **Tamaños de muestra** | 1 000 · 10 000 · 100 000 · 1 000 000 |
| **Semilla** | 42 |
| **Muestra representada en la gráfica** | 10 000 puntos |

La aplicación estima π a partir de la proporción de puntos aleatorios que caen dentro de un cuarto de círculo inscrito en el cuadrado unidad. También calcula el error absoluto y el tiempo de ejecución para cada tamaño de muestra.

## Contenido

- [1. Descripción](#1-descripción)
- [2. Objetivos](#2-objetivos)
- [3. Fundamento matemático](#3-fundamento-matemático)
- [4. Metodología de simulación](#4-metodología-de-simulación)
- [5. Arquitectura](#5-arquitectura)
- [6. Instalación y ejecución](#6-instalación-y-ejecución)
- [7. Resultados](#7-resultados)
- [8. Visualización](#8-visualización)
- [9. Preguntas de control](#9-preguntas-de-control)
- [10. Conclusiones](#10-conclusiones)
- [11. Referencias y equipo](#11-referencias-y-equipo)

---

## 1. Descripción

Esta práctica implementa el método Monte Carlo para estimar el valor del número π mediante la generación de coordenadas aleatorias dentro del cuadrado unidad. Se determina qué puntos pertenecen a un cuarto de círculo de radio uno y, a partir de esa proporción, se obtiene una aproximación de π.

El programa ejecuta el experimento con cuatro tamaños de muestra, presenta una tabla comparativa con el valor estimado, el error absoluto y el tiempo de ejecución, y genera una gráfica con una muestra de 10 000 puntos.

**Configuración de la práctica**

| Campo | Valor |
| --- | --- |
| Asignatura | Simulación |
| Unidad | U2 |
| Práctica | APE 007 |
| Lenguaje | Python |
| Bibliotecas | NumPy y Matplotlib |
| Semilla | 42 |
| Tamaños de muestra | 1 000, 10 000, 100 000 y 1 000 000 |
| Tamaño usado para la gráfica | 10 000 |

---

## 2. Objetivos

### Objetivo general

Aplicar el método Monte Carlo para estimar el valor del número π mediante la generación de puntos aleatorios, analizando el comportamiento de la aproximación al variar el tamaño de la muestra.

### Objetivos específicos

- Generar coordenadas aleatorias dentro del intervalo [0, 1] para los ejes x e y.
- Identificar los puntos que se encuentran dentro del cuarto de círculo mediante una condición geométrica.
- Estimar π utilizando la proporción entre los puntos interiores y el total de puntos generados.
- Comparar los resultados obtenidos con diferentes tamaños de muestra.
- Calcular el error absoluto y medir el tiempo de ejecución.
- Representar gráficamente los puntos interiores y exteriores al cuarto de círculo.

---

## 3. Fundamento matemático

### 3.1. Método Monte Carlo

Monte Carlo es un método numérico que utiliza números aleatorios para aproximar resultados de problemas matemáticos. En esta práctica se aplica para estimar el área de un cuarto de círculo y, mediante esa área, aproximar el valor de π.

### 3.2. Relación geométrica

Se considera un cuadrado de lado 1, cuya área es:

$$
A_{\text{cuadrado}}=1
$$

Dentro de él se encuentra un cuarto de círculo de radio 1. Su área es:

$$
A_{\text{cuarto de círculo}}=\frac{\pi r^2}{4}=\frac{\pi}{4}
$$

Como el área del cuadrado es uno, la proporción teórica de puntos que caen dentro del cuarto de círculo corresponde a:

$$
\frac{A_{\text{cuarto de círculo}}}{A_{\text{cuadrado}}}=\frac{\pi}{4}
$$

### 3.3. Estimación de π

Si \(N\) representa el total de puntos generados y \(N_c\) el número de puntos que caen dentro del cuarto de círculo, entonces:

$$
\frac{N_c}{N}\approx\frac{\pi}{4}
$$

Despejando π:

$$
\boxed{\pi_{\text{estimado}}=4\left(\frac{N_c}{N}\right)}
$$

### 3.4. Condición para determinar los puntos interiores

Cada punto se genera con coordenadas aleatorias:

$$
x,y\in[0,1)
$$

Para comprobar si se encuentra dentro del cuarto de círculo se utiliza:

$$
\boxed{x^2+y^2\leq1}
$$

Si la condición se cumple, el punto se cuenta como interior; de lo contrario, se considera exterior.

### 3.5. Error absoluto

La diferencia entre el valor real de π y el valor estimado se calcula mediante:

$$
E_a=\left|\pi-\pi_{\text{estimado}}\right|
$$

En Python, el valor de referencia se obtiene mediante `numpy.pi`.

---

## 4. Metodología de simulación

El experimento sigue el procedimiento descrito a continuación:

1. Se inicializa el generador pseudoaleatorio de NumPy con la semilla 42.
2. Se establece el conjunto de tamaños de muestra: 1 000, 10 000, 100 000 y 1 000 000.
3. Para cada tamaño de muestra se generan arreglos de coordenadas aleatorias x e y.
4. Se evalúa la condición \(x^2+y^2\leq1\) para clasificar los puntos.
5. Se cuenta el número de puntos interiores y se calcula la aproximación de π.
6. Se calcula el error absoluto respecto a `numpy.pi`.
7. Se mide el tiempo empleado en la simulación mediante `time.perf_counter()`.
8. Se muestran los resultados en una tabla.
9. Para la muestra de 10 000 puntos se conservan las coordenadas y la clasificación para construir la gráfica.

El generador se inicializa nuevamente con la misma semilla para cada tamaño de muestra. Por ello, las simulaciones comienzan con la misma secuencia pseudoaleatoria y procesan diferentes cantidades de puntos. El tiempo medido puede variar según el equipo y las condiciones de ejecución.

---

## 5. Arquitectura

El proyecto utiliza la arquitectura **Modelo–Vista–Controlador (MVC)** para separar la lógica de simulación, la coordinación del experimento y la presentación de resultados.

```mermaid
flowchart TD
    A[main.py] --> B[MonteCarloController]
    B --> C[MonteCarloModel]
    C --> D[NumPy: generación de coordenadas]
    D --> E[Evaluación x² + y² ≤ 1]
    E --> F[Conteo de puntos interiores]
    F --> G[Estimación de π y error absoluto]
    G --> H[Diccionario de resultados]
    H --> B
    B --> I[MonteCarloView]
    I --> J[Tabla de resultados]
    I --> K[Gráfica de dispersión PNG]
```

### Estructura del código

```text
APE 7 Python/
├── .gitignore
├── controlador.py
├── grafica_montecarlo.png
├── main.py
├── modelo.py
├── vista.py
└── README.md
```

| Componente | Responsabilidad |
| --- | --- |
| [main.py](main.py) | Define los tamaños de muestra, crea los objetos e inicia el experimento. |
| [modelo.py](modelo.py) | Genera las coordenadas con NumPy, clasifica los puntos y calcula π, el error y el tiempo. |
| [controlador.py](controlador.py) | Ejecuta las simulaciones para cada tamaño de muestra y coordina la presentación. |
| [vista.py](vista.py) | Imprime la tabla y construye la gráfica de dispersión con Matplotlib. |
| [.gitignore](.gitignore) | Define los archivos y carpetas que Git debe ignorar. |

---

## 6. Instalación y ejecución

### Herramientas y dependencias

| Dependencia | Versión recomendada | Uso |
| --- | --- | --- |
| Python | 3.10 o superior | Ejecución del programa |
| NumPy | 1.26 o superior | Generación pseudoaleatoria y operaciones numéricas |
| Matplotlib | 3.8 o superior | Construcción de la gráfica |
| Visual Studio Code | Versión actual | Edición y ejecución del proyecto |

### Instalación de Python

Para ejecutar el proyecto es necesario instalar Python 3.10 o una versión superior.

#### Windows

1. Ingresar a la página oficial: https://www.python.org/downloads/
2. Descargar una versión compatible de Python 3.10 o superior.
3. Ejecutar el instalador.
4. Activar la opción **Add Python to PATH** antes de iniciar la instalación.
5. Completar el proceso de instalación.

También se puede instalar mediante PowerShell:

```powershell
winget install Python.Python.3.12
```

Verificar la instalación:

```powershell
python --version
py --version
```

#### Ubuntu / Linux

Actualizar los repositorios:

```bash
sudo apt update
```

Instalar Python, pip y el módulo necesario para crear entornos virtuales:

```bash
sudo apt install python3 python3-pip python3-venv -y
```

Verificar la instalación:

```bash
python3 --version
pip3 --version
```

### Configuración del entorno virtual

Se recomienda utilizar un entorno virtual para mantener las dependencias del proyecto separadas de las instalaciones generales de Python.

#### Windows (PowerShell)

Crear el entorno virtual:

```powershell
py -m venv .venv
```

Activarlo:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación por las políticas de ejecución, utilizar:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Confirmar la autorización cuando se solicite y volver a activar el entorno virtual.

#### Ubuntu / Linux

Crear el entorno virtual:

```bash
python3 -m venv .venv
```

Activarlo:

```bash
source .venv/bin/activate
```

Cuando el entorno esté activo, aparecerá `(.venv)` al inicio de la terminal.

### Instalación de dependencias

Con el entorno virtual activado, actualizar pip:

```bash
python -m pip install --upgrade pip
```

Instalar NumPy y Matplotlib:

```bash
python -m pip install numpy matplotlib
```

Comprobar que las bibliotecas se instalaron correctamente:

```bash
python -c "import numpy; import matplotlib; print('NumPy:', numpy.__version__); print('Matplotlib:', matplotlib.__version__)"
```

### Ejecución en Windows

Abrir PowerShell dentro de la carpeta `APE 7 Python`.

Activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ejecutar el programa principal:

```powershell
python main.py
```

### Ejecución en Ubuntu / Linux

Abrir una terminal dentro de la carpeta `APE 7 Python`.

Activar el entorno virtual:

```bash
source .venv/bin/activate
```

Ejecutar el programa:

```bash
python main.py
```

El programa mostrará la tabla comparativa de las estimaciones de π y generará la gráfica de dispersión utilizando Matplotlib.

Para salir del entorno virtual después de trabajar:

```bash
deactivate
```

### Solución de problemas frecuentes

| Problema | Posible solución |
| --- | --- |
| `python is not recognized` | Comprobar que Python esté instalado y agregado a la variable PATH. En Windows también se puede utilizar `py`. |
| `python3: command not found` | Instalar Python desde los repositorios de Ubuntu mediante apt. |
| `No module named numpy` | Activar el entorno virtual e instalar NumPy mediante pip. |
| `No module named matplotlib` | Instalar Matplotlib dentro del entorno virtual activo. |
| `Activate.ps1 cannot be loaded` | Revisar la política de ejecución de PowerShell y utilizar `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| `externally-managed-environment` | Crear y activar un entorno virtual antes de instalar las bibliotecas. |
| `No such file or directory: main.py` | Comprobar que la terminal esté ubicada en la carpeta correcta del proyecto. |
| No aparece la gráfica | Verificar la instalación de Matplotlib y comprobar que el entorno gráfico esté disponible. |
| La terminal utiliza otro Python | Comprobar que el entorno virtual esté activado y utilizar `python -m pip` para instalar las dependencias. |

**Recomendación:** Activar siempre el entorno virtual antes de instalar bibliotecas o ejecutar el programa. Esto permite mantener organizadas las dependencias y evitar conflictos con otras instalaciones de Python.

### Configuración

Los tamaños de muestra y la cantidad usada para la gráfica se encuentran en `main.py`:

```python
muestras = [1000, 10000, 100000, 1000000]
controlador.ejecutar_experimento(muestras, n_grafico=10000)
```

La semilla se establece al crear el modelo:

```python
modelo = MonteCarloModel(semilla=42)
```

---

## 7. Resultados

### 7.1. Tabla comparativa

Al ejecutar el programa se obtiene una tabla con las siguientes columnas:

| Columna | Descripción |
| --- | --- |
| N | Cantidad de puntos generados en la simulación. |
| Pi Estimado | Aproximación de π obtenida mediante Monte Carlo. |
| Error Absoluto | Diferencia absoluta entre `numpy.pi` y el valor estimado. |
| Tiempo Python (ms) | Tiempo empleado en la ejecución, expresado en milisegundos. |

Los valores numéricos se calculan durante la ejecución y se imprimen directamente en la terminal. El tiempo depende del equipo, de la carga del sistema y del entorno de ejecución; por ello, no se fija como un valor permanente en este documento.

### 7.2. Análisis de los resultados

El experimento permite observar cómo cambia la estimación de π al incrementar la cantidad de puntos generados. Con muestras mayores se dispone de más observaciones para aproximar la proporción geométrica del cuarto de círculo.

Sin embargo, el método es probabilístico: una muestra más grande no garantiza que cada ejecución individual tenga un error menor que la anterior. La semilla fija permite repetir la secuencia pseudoaleatoria bajo las mismas condiciones de implementación.

---

## 8. Visualización

La vista utiliza Matplotlib para construir una gráfica cuadrada con los 10 000 puntos de la simulación seleccionada.

- **Puntos azules:** coordenadas que cumplen \(x^2+y^2\leq1\), ubicadas dentro del cuarto de círculo.
- **Puntos naranjas:** coordenadas que no cumplen la condición, ubicadas fuera del cuarto de círculo.
- **Ejes:** representan los valores de x e y.
- **Escala:** se mantiene la misma proporción en ambos ejes mediante `plt.axis('equal')`.
- **Leyenda:** identifica los puntos interiores y exteriores.

### Gráfica generada

![Gráfica del método Monte Carlo implementado en Python](grafica_montecarlo.png)

La imagen se guarda automáticamente al ejecutar el programa. Si no aparece en el repositorio, primero se debe ejecutar `main.py`.

---

## 9. Preguntas de control

<details>
<summary>1. ¿Qué es el método Monte Carlo?</summary>

Es una técnica numérica que utiliza números aleatorios para aproximar resultados matemáticos mediante experimentos repetidos.

</details>

<details>
<summary>2. ¿Por qué se puede utilizar Monte Carlo para estimar π?</summary>

Porque la proporción de puntos que caen dentro del cuarto de círculo respecto al total de puntos se aproxima a la relación entre sus áreas, que es π/4.

</details>

<details>
<summary>3. ¿Qué representa la condición x² + y² ≤ 1?</summary>

Determina si un punto está dentro o sobre el límite del cuarto de círculo de radio uno centrado en el origen.

</details>

<details>
<summary>4. ¿Cómo se calcula el valor estimado de π?</summary>

Se multiplica por cuatro la división entre el número de puntos interiores y el total de puntos generados.

</details>

<details>
<summary>5. ¿Qué función cumple la semilla?</summary>

Permite inicializar el generador pseudoaleatorio para obtener una secuencia repetible bajo las mismas condiciones.

</details>

<details>
<summary>6. ¿Qué sucede al aumentar el tamaño de la muestra?</summary>

Se utilizan más puntos para estimar la proporción de áreas. En general, la estimación tiende a estabilizarse, aunque no se garantiza una reducción del error en cada ejecución.

</details>

<details>
<summary>7. ¿Qué representa el error absoluto?</summary>

La diferencia no negativa entre el valor real de π y el valor aproximado obtenido en la simulación.

</details>

<details>
<summary>8. ¿Por qué se mide el tiempo de ejecución?</summary>

Para observar cuánto tarda el programa en procesar cada tamaño de muestra y comparar el costo computacional de las simulaciones.

</details>

<details>
<summary>9. ¿Qué función cumple la arquitectura MVC?</summary>

Separa el modelo, que contiene la lógica; la vista, que presenta los resultados; y el controlador, que coordina la ejecución.

</details>

<details>
<summary>10. ¿Por qué los resultados pueden variar al cambiar la semilla?</summary>

Porque una semilla diferente produce otra secuencia pseudoaleatoria y, por tanto, puede generar una proporción distinta de puntos interiores.

</details>

---

## 10. Conclusiones

- El método Monte Carlo permite aproximar el valor de π mediante la generación de puntos aleatorios y la relación geométrica entre el cuadrado unidad y el cuarto de círculo.
- La implementación ejecuta el experimento con cuatro tamaños de muestra, lo que permite comparar la estimación, el error absoluto y el tiempo de ejecución.
- NumPy facilita la generación de coordenadas y la clasificación vectorizada de los puntos mediante una condición matemática.
- La representación gráfica con Matplotlib permite identificar visualmente los puntos que pertenecen al cuarto de círculo y los que quedan fuera.
- La arquitectura MVC organiza el programa en componentes con responsabilidades diferenciadas y facilita su mantenimiento.

---

## 11. Referencias y equipo

**Fuente académica:** Guía de Actividades Práctico-Experimentales Nro. 007, asignatura Simulación, Unidad 2, Universidad Nacional de Loja.

**Repositorio del portafolio:** [Potafolio_Simulacion_U2](https://github.com/MariaCVR/Potafolio_Simulacion_U2)

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#estimación-del-número-π-mediante-el-método-monte-carlo)

</div>
