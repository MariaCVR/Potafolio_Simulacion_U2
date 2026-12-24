<div align="center">

# Generador Congruencial Lineal (LCG)

**Implementación y análisis en Python y Java**

Universidad Nacional de Loja · Carrera de Computación

**Simulación — Unidad 2 · Semana 5 · Práctica Nro. 05**

Quinto ciclo · María del Cisne Valarezo Román

![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-JDK-E76F00?style=flat-square)
![Ubuntu](https://img.shields.io/badge/Linux-Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![MVC](https://img.shields.io/badge/Arquitectura-MVC-635BFF?style=flat-square)
![CSV](https://img.shields.io/badge/Resultados-CSV-248A52?style=flat-square)

[Descripción](#1-descripción-del-proyecto) · [Instalación](#6-instalación-y-configuración) · [Ejecución](#7-uso-del-proyecto) · [Resultados](#8-resultados-de-la-práctica) · [Conclusiones](#10-conclusiones)

</div>

---

## Resultados en breve

| Observaciones por ejecución | Semillas evaluadas | Coincidencia Python–Java | Período teórico |
| :---: | :---: | :---: | :---: |
| **10 000** | **2** | **100 %** | **2³²** |

La coincidencia se obtuvo para cada semilla evaluada; el período es un resultado matemático, no una medición experimental del ciclo completo.

## Contenido

- [1. Descripción del proyecto](#1-descripción-del-proyecto)
- [2. Tecnologías utilizadas](#2-tecnologías-utilizadas)
- [3. Fundamento matemático](#3-fundamento-matemático)
- [4. Arquitectura del proyecto](#4-arquitectura-del-proyecto)
- [5. Estructura del proyecto](#5-estructura-del-proyecto)
- [6. Instalación y configuración](#6-instalación-y-configuración)
- [7. Uso del proyecto](#7-uso-del-proyecto)
- [8. Resultados de la práctica](#8-resultados-de-la-práctica)
- [9. Preguntas de control](#9-preguntas-de-control)
- [10. Conclusiones](#10-conclusiones)
- [11. Referencia académica](#11-referencia-académica)
- [12. Autoría](#12-autoría)

---

## 1. Descripción del proyecto

Este proyecto implementa el Generador Congruencial Lineal (LCG) en Python y Java para estudiar la generación de números pseudoaleatorios y comprobar que un mismo algoritmo matemático produce resultados reproducibles cuando se utilizan parámetros y semillas idénticos.

El sistema genera 10 000 observaciones por ejecución, normaliza los valores, presenta las primeras 20 observaciones en consola y almacena los resultados en CSV para comparar ambas implementaciones. Python permite graficar la secuencia y cuenta con un módulo de análisis que presenta las comparaciones y el período en consola.

**Objetivo general:** comprender el funcionamiento de un generador pseudoaleatorio mediante la implementación del método LCG.

**Objetivos específicos**

- Implementar un generador LCG en Python.
- Implementar el mismo algoritmo en Java.
- Comparar las secuencias generadas y analizar sus propiedades.

---

## 2. Tecnologías utilizadas

| Tecnología | Aplicación |
| --- | --- |
| Python | Generación, visualización y comparación de resultados. |
| Java y JDK | Implementación y compilación del generador en Java. |
| Matplotlib | Gráfica de dispersión de la secuencia generada. |
| `csv`, `pathlib`, `math`, `statistics` | Exportación, acceso a archivos y análisis matemático en Python. |
| Linux (Ubuntu) | Entorno de ejecución previsto en la documentación. |
| Visual Studio Code | Desarrollo del código fuente. |
| Git y GitHub | Control de versiones y publicación del proyecto. |

---

## 3. Fundamento matemático

El generador utiliza la relación de recurrencia:

$$
X_{n+1}=(aX_n+c)\bmod m
$$

Los valores se normalizan mediante:

$$
U_n=\frac{X_n}{m},\qquad 0\leq U_n<1
$$

| Parámetro | Significado | Valor |
| --- | --- | --- |
| `a` | Multiplicador | 1664525 |
| `c` | Incremento | 1013904223 |
| `m` | Módulo | 4294967296 (2³²) |
| `X₀` | Semilla inicial | 12345 |
| `N` | Observaciones por ejecución | 10000 |

La primera observación corresponde a $X_1$, calculado a partir de la semilla $X_0$. En Java se utiliza el tipo `long` para almacenar los estados y realizar la multiplicación sin desbordar el rango disponible. En Python se utilizan enteros de precisión arbitraria. La división para normalizar los valores en Java se realiza con `double`.

---

## 4. Arquitectura del proyecto

El código sigue la arquitectura Modelo-Vista-Controlador (MVC): el modelo realiza los cálculos, la vista presenta los resultados y recibe las entradas, y el controlador coordina las operaciones. Los archivos principales inician los respectivos controladores.

```mermaid
flowchart LR
    U[Usuario] --> V[Vista]
    V -->|Opciones y semilla| C[Controlador]
    C -->|Solicitud de cálculo| M[Modelo LCG]
    M -->|Observaciones| C
    C -->|Resultados| V
    C -->|Exportación| F[(CSV)]
    F -->|Lectura| A[Controlador de análisis]
    A --> MA[Modelo de análisis]
    MA --> A
    A --> VA[Vista de análisis en consola]
```

El esquema representa la arquitectura lógica compartida por las implementaciones y el módulo de análisis de Python.

---

## 5. Estructura del proyecto

```text
APE05/
├── python/
│   ├── modelo/
│   │   ├── modelo_lcg.py
│   │   └── modelo_analisis.py
│   ├── vista/
│   │   ├── vista_lcg.py
│   │   └── vista_analisis.py
│   ├── controlador/
│   │   ├── controlador_lcg.py
│   │   └── controlador_analisis.py
│   ├── main.py
│   └── main_analisis.py
├── java/
│   ├── modelo/ModeloLCG.java
│   ├── vista/VistaLCG.java
│   ├── controlador/ControladorLCG.java
│   └── Main.java
├── resultados/
│   ├── semilla_12345/
│   │   ├── resultados_python.csv
│   │   └── resultados_java.csv
│   └── semilla_54321/
│       ├── resultados_python.csv
│       └── resultados_java.csv
├── graficas/
│   ├── secuencia_python_12345.png
│   └── secuencia_python_54321.png
├── requirements.txt
├── .gitignore
└── README.md
```

| Elemento | Responsabilidad |
| --- | --- |
| `modelo/` | Algoritmo LCG y cálculos de análisis. |
| `vista/` | Menús, tablas, mensajes y visualización de la secuencia en Python. |
| `controlador/` | Coordinación de operaciones y gestión de los resultados. |
| `main.py`, `Main.java` | Puntos de entrada de los generadores. |
| `main_analisis.py` | Punto de entrada del módulo de análisis en consola. |
| `resultados/` | CSV generados para cada semilla y lenguaje. |
| `graficas/` | Imágenes de las secuencias generadas por Python. |
| `requirements.txt` | Dependencias de Python. |

---

## 6. Instalación y configuración

### Requisitos previos

Tener instalados Python 3, un JDK con compilador `javac` y, si se desea trabajar con el repositorio, Git. Ejecutar todos los comandos desde la raíz del proyecto.

Para obtener el proyecto desde GitHub:

```bash
git clone https://github.com/MariaCVR/Potafolio_Simulacion_U2.git
cd Potafolio_Simulacion_U2/APE05
```

### Linux (Ubuntu)

El proyecto se configura para su ejecución en Linux, de acuerdo con el entorno indicado en la guía de la práctica.

Verificar las herramientas y preparar el entorno virtual:

```bash
python3 --version
java -version
javac -version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Si faltan las herramientas en Ubuntu, pueden instalarse mediante:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip default-jdk git
```

Para visualizar las gráficas de Matplotlib se requiere una sesión con soporte gráfico. Los comandos de las siguientes secciones se ejecutan desde la raíz del proyecto, con el entorno virtual activado.

### Configuración de Java en Visual Studio Code (opcional)

Si el editor no reconoce los paquetes, crear `.vscode/settings.json` en la raíz del proyecto (fuera de `.venv`) con:

```json
{
    "java.project.sourcePaths": ["java"],
    "java.project.outputPath": "java/out"
}
```

Si es necesario, ejecutar `Java: Clean Java Language Server Workspace` desde la paleta de comandos. Para Python, seleccionar el intérprete del entorno `.venv`.

---

## 7. Uso del proyecto

### Generador Python

```bash
python python/main.py
```

| Opción | Acción |
| --- | --- |
| 1 | Generar 10 000 observaciones, mostrar las primeras 20 y guardar el CSV. |
| 2 | Cambiar la semilla inicial. |
| 3 | Graficar la secuencia previamente generada. |
| 4 | Salir. |

La semilla inicial es `12345`. Para el segundo experimento, seleccionar la opción 2 e introducir `54321`, luego la opción 1. La opción 3 muestra la gráfica y la guarda en `graficas/`. Cerrar la ventana gráfica para regresar al menú.

### Generador Java

Compilar desde la raíz:

```bash
javac -encoding UTF-8 -d java/out java/modelo/ModeloLCG.java java/vista/VistaLCG.java java/controlador/ControladorLCG.java java/Main.java
```

Ejecutar:

```bash
java -cp java/out Main
```

| Opción | Acción |
| --- | --- |
| 1 | Generar 10 000 observaciones, mostrar las primeras 20 y guardar el CSV. |
| 2 | Cambiar la semilla inicial. |
| 3 | Salir. |

Generar primero los resultados con `12345` y repetir con `54321`.

### Módulo de análisis

```bash
python python/main_analisis.py
```

| Opción | Acción |
| --- | --- |
| 1 | Comparar Python y Java para una misma semilla. |
| 2 | Comparar los resultados de dos semillas. |
| 3 | Analizar el período del LCG. |
| 4 | Salir. |

Para las opciones 1 y 2 deben existir los CSV correspondientes. Los resultados de este módulo se presentan exclusivamente en consola.

### Secuencia de pruebas

1. Ejecutar el generador de Python. Seleccionar `1` para generar los valores de la semilla inicial, `3` para graficarlos, cerrar la gráfica, seleccionar `2`, ingresar `54321`, seleccionar `1` y `3` nuevamente, cerrar la gráfica y salir con `4`.

2. Ejecutar Java. Seleccionar `1`, después `2`, introducir `54321`, seleccionar `1` y salir con `3`.

3. Ejecutar el módulo de análisis. Seleccionar `1` con `12345`, repetir con `54321`, seleccionar `2` para comparar ambas semillas y finalmente `3` para verificar las condiciones del período. Salir con `4`.

---

## 8. Resultados de la práctica

### 8.1. Comparación de las primeras 20 observaciones

Los siguientes valores corresponden a las ejecuciones realizadas con la semilla inicial `12345`.

| N.º | Python (X) | Java (X) | ¿Coinciden? |
| --- | --- | --- | --- |
| 1 | 87628868 | 87628868 | Sí |
| 2 | 71072467 | 71072467 | Sí |
| 3 | 2332836374 | 2332836374 | Sí |
| 4 | 2726892157 | 2726892157 | Sí |
| 5 | 3908547000 | 3908547000 | Sí |
| 6 | 483019191 | 483019191 | Sí |
| 7 | 2129828778 | 2129828778 | Sí |
| 8 | 2355140353 | 2355140353 | Sí |
| 9 | 2560230508 | 2560230508 | Sí |
| 10 | 3364893915 | 3364893915 | Sí |
| 11 | 171172990 | 171172990 | Sí |
| 12 | 3194601925 | 3194601925 | Sí |
| 13 | 4148119648 | 4148119648 | Sí |
| 14 | 316399679 | 316399679 | Sí |
| 15 | 3004788882 | 3004788882 | Sí |
| 16 | 1976948425 | 1976948425 | Sí |
| 17 | 1702883732 | 1702883732 | Sí |
| 18 | 4121112547 | 4121112547 | Sí |
| 19 | 1744294886 | 1744294886 | Sí |
| 20 | 4092090893 | 4092090893 | Sí |

### 8.2. Comparación con una segunda semilla

Se modificó la semilla a `54321`, conservando los demás parámetros. Las primeras 20 observaciones normalizadas obtenidas en Python para cada semilla fueron:

| N.º | U (12345) | U (54321) |
| --- | --- | --- |
| 1 | 0.0204026857 | 0.2883033669 |
| 2 | 0.0165478482 | 0.3977943386 |
| 3 | 0.5431557945 | 0.8575955289 |
| 4 | 0.6349040561 | 0.4338794921 |
| 5 | 0.9100295138 | 0.4976655729 |
| 6 | 0.1124616691 | 0.0238184889 |
| 7 | 0.4958894053 | 0.7063563173 |
| 8 | 0.5483488443 | 0.9850727303 |
| 9 | 0.5961001171 | 0.4225403676 |
| 10 | 0.7834504161 | 0.2414156541 |
| 11 | 0.0398543174 | 0.6276692650 |
| 12 | 0.7438012224 | 0.4194388532 |
| 13 | 0.9658093676 | 0.6931264680 |
| 14 | 0.0736675409 | 0.5701955238 |
| 15 | 0.6996069294 | 0.9403031119 |
| 16 | 0.4602941743 | 0.2734275314 |
| 17 | 0.3964835154 | 0.1976983054 |
| 18 | 0.9595212869 | 0.0077989462 |
| 19 | 0.4061253010 | 0.7770410324 |
| 20 | 0.9527641565 | 0.4605979633 |

### 8.3. Resumen de las comparaciones

| Comparación | Observaciones comparadas | Coincidencias | Diferencias | Porcentaje de coincidencia |
| --- | --- | --- | --- | --- |
| Python vs. Java — semilla 12345 | 10000 | 10000 | 0 | 100 % |
| Python vs. Java — semilla 54321 | 10000 | 10000 | 0 | 100 % |
| Python — semilla 12345 vs. 54321 | 10000 | 0 | 10000 | 0 % |

Las comparaciones se realizaron sobre los CSV producidos por los generadores. Las coincidencias entre distintas semillas se refieren a valores ubicados en la misma posición, no a la intersección completa de ambos conjuntos ni a una prueba de independencia.

Como observación complementaria, la consola registró cero repeticiones dentro de cada muestra. La media y la varianza se aproximaron a las referencias de una distribución uniforme continua; esto no constituye una prueba formal de uniformidad.

### 8.4. Gráfica de la secuencia

La gráfica de dispersión representa en el eje horizontal el número de observación y en el eje vertical el valor normalizado $U_n$. Cada punto corresponde a una de las 10 000 observaciones.

#### Semilla 12345

![Secuencia LCG con semilla 12345](graficas/secuencia_python_12345.png)

#### Semilla 54321

![Secuencia LCG con semilla 54321](graficas/secuencia_python_54321.png)

En esta gráfica se observa una dispersión de los valores a lo largo del intervalo [0, 1), sin una tendencia creciente o decreciente evidente. Esta observación visual no demuestra por sí sola independencia ni uniformidad estadística.

> **Reproducción:** La gráfica de la semilla 12345 puede reproducirse seleccionando las opciones 1 y 3 en el generador Python con su semilla inicial. Ambas imágenes se encuentran en `graficas/`.

### 8.5. Análisis del período

El período es el número de estados que recorre el generador antes de regresar a la semilla inicial y repetir la secuencia.

Para determinar el período teórico se aplica el teorema de Hull-Dobell al generador congruencial lineal mixto:

| Condición | Verificación | Resultado |
| --- | --- | --- |
| El incremento `c` y el módulo `m` son coprimos. | MCD(1013904223, 4294967296) = 1 | Cumple |
| `a − 1` es divisible por todos los factores primos de `m`. | El único factor primo de 2³² es 2; 1664524 / 2 = 832262. | Cumple |
| Si `m` es divisible por 4, `a − 1` también lo es. | 1664524 / 4 = 416131. | Cumple |

Al satisfacerse las tres condiciones, el período es máximo:

$$
T=m=2^{32}=4294967296
$$

Las 10 000 observaciones representan aproximadamente el 0,000232831 % del período teórico. En las ejecuciones de ambas semillas se registraron cero repeticiones dentro de cada secuencia, lo cual es consistente con el período calculado, aunque no constituye una demostración experimental del período completo.

El cambio de semilla modifica el punto inicial dentro del mismo ciclo, pero no el período, porque los parámetros `a`, `c` y `m` permanecen constantes. Las condiciones del teorema pueden verificarse mediante la opción 3 del módulo de análisis, sin recorrer los más de cuatro mil millones de estados. El valor indicado es una demostración matemática; no se dispone aquí de la salida de consola de esa opción.

---

## 9. Preguntas de control

### 1. ¿Qué significa pseudoaleatorio?

Un número pseudoaleatorio es un valor generado mediante un procedimiento determinista que busca reproducir ciertas características de una secuencia aleatoria. En el LCG, cada estado se calcula mediante una ecuación a partir del estado anterior. Por ello, si se mantienen los parámetros y la semilla, se reproduce exactamente la misma secuencia.

### 2. ¿Qué función cumple la semilla?

La semilla representa el estado inicial del generador y determina el punto desde el cual comienza la secuencia. Utilizar la misma semilla permite reproducir un experimento, mientras que cambiarla modifica los valores obtenidos. Para los parámetros utilizados, cualquier semilla válida pertenece al mismo ciclo de período completo.

### 3. ¿Qué significa período?

El período es la cantidad de estados que recorre un generador antes de regresar a un estado y comenzar a repetir la secuencia. En esta práctica, las condiciones de Hull-Dobell permiten determinar un período máximo de 2³² estados, independientemente de que solo se hayan generado 10 000 observaciones en cada ejecución.

### 4. ¿Qué ocurre si se utilizan parámetros inadecuados?

Una selección inadecuada de los parámetros puede producir períodos cortos, repeticiones prematuras y patrones que reduzcan la calidad de los números obtenidos. Incluso un LCG de período completo puede presentar dependencias entre observaciones, por lo que un período largo no garantiza por sí solo una buena calidad estadística. El LCG empleado no es apropiado para aplicaciones criptográficas.

### 5. ¿Qué ventaja tiene implementar el mismo algoritmo en dos lenguajes?

Permite comprobar que la lógica matemática es reproducible en diferentes entornos de programación e identificar errores relacionados con los tipos de datos, la aritmética o la normalización. En esta práctica se verificó una coincidencia del 100 % entre Python y Java para las dos semillas estudiadas, lo que respalda la equivalencia de ambas implementaciones.

---

## 10. Conclusiones

Se implementó el Generador Congruencial Lineal en Python y Java utilizando los parámetros establecidos en la guía y una arquitectura Modelo-Vista-Controlador. Ambas implementaciones permitieron generar 10 000 observaciones por ejecución.

La comparación de las secuencias correspondientes a las semillas 12345 y 54321 presentó 10 000 coincidencias entre Python y Java para cada semilla, sin diferencias. Esto confirma la reproducibilidad del algoritmo en los experimentos realizados.

La gráfica de dispersión permitió observar el comportamiento de los valores normalizados en el intervalo [0, 1). El cambio de semilla produjo 10 000 diferencias al comparar las mismas posiciones, mostrando la influencia del estado inicial.

Mediante las condiciones del teorema de Hull-Dobell se determinó un período teórico de 2³² estados. La ausencia de repeticiones en las muestras es consistente con este resultado, aunque no demuestra por sí sola el período completo ni la independencia estadística.

---

## 11. Referencia académica

Universidad Nacional de Loja. (2026). Guía de Actividades Práctico-Experimentales Nro. 005: Práctica Nro. 05, Implementación y análisis del Generador Congruencial Lineal en Python y Java. Asignatura Simulación, quinto ciclo, Unidad 2. Docente: José O. Guamán Q.

---

## 12. Autoría

Proyecto académico de la carrera de Computación de la Universidad Nacional de Loja.

**María del Cisne Valarezo Román**

[Volver al inicio](#generador-congruencial-lineal-lcg)
