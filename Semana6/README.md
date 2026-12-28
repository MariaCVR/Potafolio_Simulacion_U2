<div align="center">

# Validación estadística de números pseudoaleatorios

**Chi-cuadrado · Kolmogorov–Smirnov · Generador congruencial lineal**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Simulación — Quinto ciclo · Unidad 2 · Semana 6 · APE 006**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-JDK%2017%2B-E76F00?style=flat-square)
![SciPy](https://img.shields.io/badge/SciPy-Estadística-8CAAE6?style=flat-square)
![MVC](https://img.shields.io/badge/Arquitectura-MVC-635BFF?style=flat-square)
![CSV](https://img.shields.io/badge/Resultados-CSV-248A52?style=flat-square)

[Descripción](#1-descripción) · [Fundamento](#3-fundamento-matemático) · [Instalación](#5-instalación-y-ejecución) · [Resultados](#7-resultados-verificados) · [Preguntas](#9-preguntas-de-control)

</div>

---

## Resultados en breve

| Implementaciones | Muestras base | Coincidencia de estados | Nivel de significancia |
| :---: | :---: | :---: | :---: |
| **Python y Java** | **10 000** | **100 %** | **0,05** |

La coincidencia se verificó para las dos semillas de trabajo con 10 000 observaciones cada una. Los resultados estadísticos no demuestran independencia ni aleatoriedad verdadera.

## Contenido

- [1. Descripción](#1-descripción)
- [2. Objetivos](#2-objetivos)
- [3. Fundamento matemático](#3-fundamento-matemático)
- [4. Arquitectura y estructura](#4-arquitectura-y-estructura)
- [5. Instalación y ejecución](#5-instalación-y-ejecución)
- [6. Archivos generados](#6-archivos-generados)
- [7. Resultados verificados](#7-resultados-verificados)
- [8. Rendimiento y reproducibilidad](#8-rendimiento-y-reproducibilidad)
- [9. Preguntas de control](#9-preguntas-de-control)
- [10. Conclusiones](#10-conclusiones)
- [11. Referencia académica](#11-referencia-académica)

---

## 1. Descripción

Se implementa un generador congruencial lineal (LCG) en Python y Java y se valida la uniformidad marginal de las muestras mediante dos pruebas de bondad de ajuste. Cada ejecución permite cambiar semilla y tamaño de muestra, calcular los estadísticos explícitamente, exportar resultados reproducibles y visualizar los datos en Python.

| Dato | Valor |
| --- | --- |
| Asignatura | Simulación |
| Unidad | U2: generación de números pseudoaleatorios y variables aleatorias |
| Práctica | 006 |
| Docente | José O. Guamán Q. |
| Fechas indicadas en la guía | 5 y 6 de noviembre de 2026 |
| Arquitectura | Modelo–Vista–Controlador |

## 2. Objetivos

**General:** evaluar la calidad estadística de una secuencia pseudoaleatoria utilizando Chi-cuadrado y Kolmogorov–Smirnov para determinar si su comportamiento es compatible con una distribución uniforme.

- Generar números pseudoaleatorios mediante LCG.
- Evaluar las frecuencias observadas en diez intervalos.
- Comparar la distribución acumulada empírica con la teórica uniforme.
- Interpretar estadísticos y valores p con un nivel de significancia de 0,05.
- Comparar configuraciones, rendimiento y reproducibilidad entre Python y Java.

---

## 3. Fundamento matemático

### 3.1 Generador congruencial lineal

$$
X_{n+1}=(aX_n+c)\bmod m,\qquad U_n=\frac{X_n}{m}\in[0,1)
$$

| Parámetro | Significado | Valor inicial |
| --- | --- | ---: |
| a | Multiplicador | 1664525 |
| c | Incremento | 1013904223 |
| m | Módulo | 4294967296 = 2³² |
| X₀ | Semilla | 12345 |
| N | Observaciones | 10 000 |

La primera observación es el estado X₁, no la semilla. Se admiten semillas enteras entre 0 y 2³²−1 y tamaños entre 50 y 1 000 000. El mínimo garantiza una frecuencia esperada por intervalo de al menos 5; el máximo limita memoria y exportaciones. En Java el producto de los parámetros fijos cabe en `long`; la división se realiza en `double`. Python utiliza enteros de precisión arbitraria en la recurrencia y almacena los estados en `uint64` y las observaciones en `float64`. Los parámetros satisfacen las condiciones de Hull–Dobell para período completo, pero eso no garantiza calidad estadística.

### 3.2 Hipótesis y criterio

$$
H_0:X\sim U(0,1),\qquad H_1:X\not\sim U(0,1),\qquad \alpha=0.05
$$

- Si p < 0,05, se rechaza H₀.
- Si p ≥ 0,05, no se rechaza H₀.

No rechazar no significa probar H₀ ni demostrar que las observaciones son independientes. Las distribuciones de referencia de ambas pruebas suponen observaciones independientes e idénticamente distribuidas bajo H₀. Un LCG es determinista y discreto, por lo que se emplean como diagnósticos de uniformidad marginal.

### 3.3 Chi-cuadrado de Pearson

Se utilizan k = 10 intervalos de igual amplitud, de la forma [j/10, (j+1)/10), para j = 0 a 9. El valor 1 se excluye del soporte generado.

$$
E_i=\frac{N}{k},\qquad \chi^2=\sum_{i=1}^{k}\frac{(O_i-E_i)^2}{E_i},\qquad gl=k-1=9
$$

El valor p es la probabilidad de cola superior bajo la distribución de referencia chi-cuadrado:

$$
p=P(\chi^2_9\geq\chi^2_{\mathrm{obs}})
$$

Python calcula esta cola con `scipy.stats.chi2.sf`. Java implementa numéricamente la gamma incompleta regularizada superior Q(9/2, χ²/2) por series o fracción continua, sin bibliotecas externas. La aproximación de la distribución de Pearson al caso multinomial mejora con frecuencias esperadas suficientes.

### 3.4 Kolmogorov–Smirnov bilateral

Se ordenan las observaciones de menor a mayor. Para la observación xᵢ (índices de 1 a N):

$$
F_n(x_i)=\frac{i}{N},\quad F(x_i)=x_i
$$

$$
D^+=\max_i\left(\frac{i}{N}-x_i\right),\quad
D^-=\max_i\left(x_i-\frac{i-1}{N}\right),\quad D=\max(D^+,D^-)
$$

Se evalúan los dos lados de cada salto de la ECDF; usar únicamente i/N perdería parte de la distancia máxima.

**Valores p:**

- Python evalúa la distribución bilateral de tamaño finito con `scipy.stats.kstwo.sf(D,N)` (evaluación numérica de SciPy).
- Java usa una aproximación asintótica corregida por tamaño finito, también calculada en Python para comparar.

$$
z=\left(\sqrt{N}+0.12+\frac{0.11}{\sqrt{N}}\right)D
$$

$$
p_{\mathrm{aprox}}=2\sum_{j=1}^{\infty}(-1)^{j-1}e^{-2j^2 z^2}
$$

Para z pequeño se usa la expresión equivalente de la CDF mediante transformación de Jacobi, evitando cancelación numérica. El valor p de Java **no es exacto para N finito**; si está cercano a 0,05, se recomienda contrastar con SciPy antes de concluir. Los estadísticos D son idénticos para secuencias idénticas.

### 3.5 Estimación de π para la tabla de la guía

La sección 6 de la guía solicita explícitamente π estimado y error. Se usa un experimento Monte Carlo con pares consecutivos (U₁,U₂), (U₃,U₄), etc. Se cuenta cuántos pares quedan dentro del cuarto de círculo unitario.

$$
P=\lfloor N/2\rfloor,\qquad
\widehat{\pi}=4\frac{\#\{(u,v):u^2+v^2\leq1\}}{P}
$$

$$
e_{\mathrm{abs}}=\lvert\widehat{\pi}-\pi\rvert
$$

Si N es impar se descarta el último valor solo para esta estimación. No se descarta ninguna observación en Chi-cuadrado o KS. Este experimento es complementario y no demuestra independencia.

---

## 4. Arquitectura y estructura

```mermaid
flowchart TD
    U[Usuario] --> V[Vista de consola]
    V --> C[Controlador]
    C --> L[Modelo LCG]
    L --> P[Modelo de pruebas]
    L --> M[Estimación de pi]
    P --> C
    M --> C
    C --> V
    C --> CSV[(CSV de secuencias y pruebas)]
    C --> G[Vista de gráficos Python]
    G --> PNG[PNG de histograma y ECDF]
    C --> B[Benchmark de generación]
```

```text
Semana6/
├── python/
│   ├── modelo/
│   │   ├── lcg.py
│   │   └── pruebas.py
│   ├── vista/
│   │   ├── consola.py
│   │   └── graficas.py
│   ├── controlador/
│   │   └── controlador.py
│   ├── main.py
│   └── requirements.txt
├── java/
│   ├── modelo/
│   │   ├── LCG.java
│   │   └── Pruebas.java
│   ├── vista/Consola.java
│   ├── controlador/Controlador.java
│   └── Main.java
├── resultados/
│   ├── python/
│   ├── java/
│   ├── comparaciones y tablas CSV
│   └── plantilla_rendimiento.csv
├── graficas/
├── tests/
├── comparar.py
├── .gitignore
└── README.md
```

| Capa | Función |
| --- | --- |
| Modelo | Recurrencia, normalización, estadísticos, valor p y π. |
| Vista | Entrada validada, tablas en consola, gráficas de Python. |
| Controlador | Coordina el flujo, exporta CSV y mide rendimiento. |

---

## 5. Instalación y ejecución

**Todos los comandos se ejecutan desde la raíz de `Semana6/`.** Se requiere Python 3.10 o superior y JDK 17 o superior; se probó Python 3.12 y Java 21 en Linux y se comprobó la ejecución de ambos programas en Windows con Python 3.13. Java no necesita Maven ni bibliotecas externas. Se recomienda VS Code como editor.

### Python

<details open>
<summary>Linux / Ubuntu</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r python/requirements.txt
python python/main.py
```

</details>

<details>
<summary>Windows / PowerShell</summary>

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r python/requirements.txt
python python/main.py
```

Si la política de ejecución impide activar el entorno, no es necesario cambiarla: usa `.\.venv\Scripts\python.exe` en lugar de `python` para los comandos de instalación y ejecución.

</details>

### Java

Verifica la instalación con `java -version` y `javac -version`. Compila y ejecuta:

```bash
javac -encoding UTF-8 -d java/out java/Main.java java/modelo/LCG.java java/modelo/Pruebas.java java/vista/Consola.java java/controlador/Controlador.java
java -cp java/out Main
```

Los mismos comandos funcionan en PowerShell y Bash.

### Menú compartido

| Opción | Acción |
| ---: | --- |
| 1 | Generar, aplicar ambas pruebas y exportar los datos. |
| 2 | Cambiar la semilla. |
| 3 | Cambiar el tamaño de muestra. |
| 4 | Medir rendimiento para los cuatro tamaños de la guía. |
| 5 | Salir. |

Se muestran las primeras 20 observaciones para no saturar la consola; todas las observaciones se guardan en CSV. Python genera las imágenes directamente en disco sin requerir interfaz gráfica.

### Ejecución no interactiva y comparación

```bash
python python/main.py --ejecutar --semilla 12345 --n 10000
java -cp java/out Main --ejecutar --semilla 12345 --n 10000
python comparar.py --semilla 12345 --n 10000

python python/main.py --ejecutar --semilla 54321 --n 10000
java -cp java/out Main --ejecutar --semilla 54321 --n 10000
python comparar.py --semilla 54321 --n 10000

python python/main.py --rendimiento --semilla 12345
java -cp java/out Main --rendimiento --semilla 12345
python comparar.py --semilla 12345 --n 10000
```

Para no guardar gráficas en una ejecución de Python, añade `--sin-graficas`. La opción de rendimiento no exporta las cuatro secuencias completas para evitar archivos innecesariamente grandes; registra su huella SHA-256, estadísticos y tiempos. Para exportar una secuencia completa de cualquier tamaño, emplea `--ejecutar --n` con ese tamaño.

### Pruebas automatizadas

```bash
python -m unittest discover -s tests -v
javac -encoding UTF-8 -cp java/out -d java/out tests/PruebasJava.java
java -cp java/out PruebasJava
```

---

## 6. Archivos generados

Cada lenguaje utiliza su propia subcarpeta de `resultados/`, evitando sobreescrituras entre implementaciones. Repetir la misma configuración reemplaza sus archivos.

| Archivo | Datos |
| --- | --- |
| `secuencia_s<semilla>_n<N>.csv` | Índice, estado entero X y valor normalizado U. |
| `frecuencias_s<semilla>_n<N>.csv` | Intervalo, O, E, aporte a χ². |
| `ks_detalle_s<semilla>_n<N>.csv` | Datos ordenados, Fn, F y diferencias para cada observación. |
| `pruebas_s<semilla>_n<N>.csv` | Estadísticos, valores p, métodos, decisiones, π, tiempo y huella. |
| `rendimiento_s<semilla>.csv` | Medianas de tiempo, π, error, estadísticos y huella. |
| `comparacion_s<semilla>_n<N>.csv` | Coincidencias exactas y máximo error de U. |
| `primeras20_s<semilla>_n<N>.csv` | Tabla de comparación de las primeras 20 observaciones. |
| `tabla_rendimiento_s<semilla>.csv` | Consolidación de los dos benchmarks. |

Los CSV usan punto decimal y coma como separador. Las imágenes de Python están en `graficas/`.

---

## 7. Resultados verificados

Los siguientes resultados proceden de las ejecuciones de Python y Java realizadas el 25 de diciembre de 2026 en la computadora del estudiante (Windows, Python 3.13). Se verificaron con la comparación directa de los CSV exportados por ambos programas.

### 7.1 Frecuencias (semilla 12345, N = 10 000)

| Intervalo | O | E | Aporte a χ² |
| --- | ---: | ---: | ---: |
| [0,0; 0,1) | 1016 | 1000 | 0,256 |
| [0,1; 0,2) | 993 | 1000 | 0,049 |
| [0,2; 0,3) | 1049 | 1000 | 2,401 |
| [0,3; 0,4) | 940 | 1000 | 3,600 |
| [0,4; 0,5) | 949 | 1000 | 2,601 |
| [0,5; 0,6) | 1063 | 1000 | 3,969 |
| [0,6; 0,7) | 1014 | 1000 | 0,196 |
| [0,7; 0,8) | 1016 | 1000 | 0,256 |
| [0,8; 0,9) | 984 | 1000 | 0,256 |
| [0,9; 1,0) | 976 | 1000 | 0,576 |
| **Total** | **10 000** | **10 000** | **14,160** |

![Histograma con diez intervalos](graficas/chi_s12345_n10000.png)

### 7.2 Comparación de pruebas por semilla (N = 10 000)

| Semilla | χ² | p χ² (ambos) | D+ | D− | D | p KS Python (finito) | p KS Java (aprox.) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12345 | 14,16 | 0,11674646 | 0,00596021 | 0,00541111 | 0,00596021 | 0,86734413 | 0,86856664 |
| 54321 | 7,234 | 0,61277099 | 0,00748122 | 0,00523815 | 0,00748122 | 0,62753504 | 0,62880354 |

En ambos casos, no se rechaza H₀ mediante las dos pruebas al nivel 0,05. Cambiar la semilla altera los estadísticos, pero no determina por sí solo cuál generador es mejor. El diferente valor p KS proviene de la aproximación de Java, no de una discrepancia en las muestras o en D.

![ECDF comparada con la distribución uniforme teórica](graficas/ks_s12345_n10000.png)

<details>
<summary>Gráficas de la segunda semilla (54321)</summary>

![Histograma de la segunda semilla](graficas/chi_s54321_n10000.png)

![ECDF de la segunda semilla](graficas/ks_s54321_n10000.png)

</details>

---

## 8. Rendimiento y reproducibilidad

### 8.1 Verificación de la secuencia

| Semilla | N | Coincidencias X | Coincidencias U | Error máximo absoluto U |
| ---: | ---: | ---: | ---: | ---: |
| 12345 | 10 000 | 10 000 (100 %) | 10 000 (100 %) | 0 |
| 54321 | 10 000 | 10 000 (100 %) | 10 000 (100 %) | 0 |

Primeros estados para la semilla 12345:

| i | X Python | X Java |
| ---: | ---: | ---: |
| 1 | 87628868 | 87628868 |
| 2 | 71072467 | 71072467 |
| 3 | 2332836374 | 2332836374 |
| 4 | 2726892157 | 2726892157 |
| 5 | 3908547000 | 3908547000 |

Comparación completa: [semilla 12345](resultados/comparacion_s12345_n10000.csv) y [semilla 54321](resultados/comparacion_s54321_n10000.csv). La tabla de primeras 20 observaciones también se incluye.

### 8.2 Tabla de rendimiento exigida por la guía

La medición es la mediana de tres repeticiones de generación (incluye asignación de arreglos y normalización; excluye análisis, CSV, hashes y gráficas), con un calentamiento previo. Mediciones realizadas en Windows en la computadora del estudiante el 25 de diciembre de 2026, mediante la opción de rendimiento de ambos programas. El rendimiento depende del hardware, carga, intérprete y JIT. El error es absoluto respecto a π; los tiempos no deben compararse como si se tratara de un benchmark exhaustivo de lenguajes.

| N | π estimado | Error | χ² | D | Tiempo Python (ms) | Tiempo Java (ms) | Huellas iguales |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 1 000 | 3,096000 | 0,04559265 | 4,12 | 0,02864249 | 0,3690 | 0,0468 | Sí |
| 10 000 | 3,165600 | 0,02400735 | 14,16 | 0,00596021 | 3,5803 | 0,4261 | Sí |
| 100 000 | 3,143120 | 0,00152735 | 9,16 | 0,00207320 | 36,0912 | 2,2505 | Sí |
| 1 000 000 | 3,141384 | 0,00020865 | 16,02272 | 0,00094412 | 387,6890 | 9,8212 | Sí |

[Tabla CSV actualizable](resultados/tabla_rendimiento_s12345.csv) · [Plantilla de mediciones](resultados/plantilla_rendimiento.csv)

La comparación automática local confirmó 10 000 coincidencias en X y U para cada semilla (error máximo 0). Se comparó la huella SHA-256 de todos los estados de cada tamaño (codificados como enteros de 8 bytes en orden big-endian). Los hashes coinciden para los cuatro tamaños. Esto aporta evidencia fuerte de igualdad sin generar CSV masivos para el benchmark. No confundir el error de π con el valor p ni con el error de reproducibilidad.

---

## 9. Preguntas de control

### 1. ¿Qué es la hipótesis nula?

Es la afirmación de referencia que se somete a contraste. En la práctica, H₀ establece que la distribución marginal de los números es uniforme en (0,1). Las pruebas buscan evidencia en contra de ese modelo.

### 2. ¿Qué representa el valor p?

Es la probabilidad, suponiendo H₀ y los supuestos del contraste, de obtener un estadístico tan extremo como el observado o más extremo. No es la probabilidad de que H₀ sea verdadera ni la probabilidad de error de una conclusión individual.

### 3. ¿Qué significa rechazar H₀?

Significa que el resultado es suficientemente incompatible con el modelo nulo, según el criterio de significancia elegido. Con α = 0,05 se rechaza cuando p < 0,05. Puede existir un error tipo I incluso si H₀ es cierta; no rechazar significa evidencia insuficiente, no aceptación definitiva.

### 4. ¿Qué diferencia existe entre Chi-cuadrado y KS?

Chi-cuadrado compara frecuencias observadas y esperadas agrupadas en intervalos; depende de la partición y utiliza una suma de discrepancias cuadráticas. KS compara las distribuciones acumuladas sin agrupar los datos y mide la máxima distancia vertical. Ambos son contrastes de bondad de ajuste, pero detectan discrepancias de formas distintas y tienen distribuciones de referencia diferentes.

### 5. ¿Por qué una prueba estadística no demuestra que un generador sea verdaderamente aleatorio?

Porque una prueba solo evalúa ciertas propiedades en una muestra finita y puede no detectar defectos (error tipo II). Un LCG es determinista, tiene un período y reproduce su secuencia con los mismos parámetros. La uniformidad marginal no garantiza independencia, imprevisibilidad ni ausencia de patrones; se necesitan pruebas complementarias y análisis del diseño. Este LCG no es adecuado para criptografía.

---

## 10. Conclusiones

- Las implementaciones reproducen los estados enteros y valores normalizados con las mismas semillas y parámetros. La comparación directa de 20 000 observaciones de dos configuraciones dio 100 % de coincidencias.
- Para N = 10 000, las dos pruebas no rechazan la uniformidad marginal en las semillas analizadas. Esto no demuestra aleatoriedad ni independencia.
- Los estadísticos χ² y D se calculan explícitamente en ambos lenguajes. El valor p de KS en Java es aproximado, mientras que Python evalúa la distribución de tamaño finito.
- El experimento de π aproxima su valor a partir de pares consecutivos; para la corrida registrada, el error disminuye al aumentar N, sin garantizar monotonicidad en otras secuencias.
- Los tiempos registrados corresponden a la computadora del estudiante. Para un millón de observaciones, Java empleó 9,8212 ms frente a 387,6890 ms de Python (aproximadamente 39,48 veces menos tiempo en esta medición). Este resultado se limita a las implementaciones y condiciones de la prueba.

## 11. Referencia académica

Universidad Nacional de Loja, Carrera de Computación. (2026). *Guía de Actividades Práctico-Experimentales Nro. 006: Validación estadística de números pseudoaleatorios mediante Chi-cuadrado y Kolmogorov-Smirnov*. Asignatura Simulación, quinto ciclo, Unidad 2. Docente: José O. Guamán Q. Bibliografía indicada en la guía: diapositivas de la semana 6.

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#validación-estadística-de-números-pseudoaleatorios)

</div>
