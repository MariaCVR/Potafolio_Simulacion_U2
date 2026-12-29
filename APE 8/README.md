# Práctica 08 · Generación de variables aleatorias mediante el método de Transformada Inversa

Proyecto de la asignatura de Simulación. Genera 10 000 observaciones uniformes y las transforma en tres muestras exponenciales con tasas $\lambda = 0.5$, $1.0$ y $2.0$. El programa ejecuta las cinco actividades en orden, presenta los resultados en la terminal y guarda las gráficas y los datos para su análisis.

## Objetivos

- Generar una muestra uniforme reproducible en el intervalo abierto $(0,1)$.
- Aplicar de forma explícita la inversa de la función de distribución acumulada exponencial.
- Contrastar las densidades y medidas experimentales con sus valores teóricos.
- Observar el efecto de la tasa $\lambda$ sobre la distribución usando la misma muestra uniforme en los tres casos.

## Fundamento matemático

### Transformada Inversa

Sea $F_X$ la función de distribución acumulada de la variable que se quiere simular. Si $U$ es uniforme en $(0,1)$, se obtiene una variable con acumulada $F_X$ mediante $X=F_X^{-1}(U)$. Para una distribución continua con acumulada estrictamente creciente en su soporte,

$$
P(X \le x) = P(U \le F_X(x)) = F_X(x).
$$

### Distribución uniforme

La variable $U(0,1)$ tiene densidad $f_U(u)=1$ en $(0,1)$ y densidad cero fuera de ese intervalo. La probabilidad de un subintervalo dentro de $(0,1)$ es igual a su longitud. Su media es $0.5$ y su varianza es $1/12$.

El generador de NumPy produce valores en $[0,1)$. Si aparece un cero, se vuelve a generar ese valor para trabajar con el intervalo abierto.

### Distribución exponencial

Para una tasa finita $\lambda>0$ y valores $x\ge 0$, la acumulada es $F_X(x)=1-e^{-\lambda x}$ y la densidad es $f_X(x)=\lambda e^{-\lambda x}$. Para $x<0$, ambas son cero. Al igualar la acumulada a $U$ y despejar $x$, se obtiene

$$
X = -\frac{\ln(1-U)}{\lambda}.
$$

El programa calcula el logaritmo con `np.log1p(-u)` para mantener la precisión cuando $u$ está cerca de cero. La media teórica es $1/\lambda$ y la varianza teórica es $1/\lambda^2$.

### Medidas y errores

La varianza experimental usa `ddof=0` y divide la suma de los cuadrados de las desviaciones por $N$. Esta elección describe la dispersión de los 10 000 datos efectivamente generados y se aplica por igual a las muestras uniformes y exponenciales.

$$
\text{Error porcentual absoluto} =
\frac{|\text{valor experimental}-\text{valor teórico}|}{|\text{valor teórico}|}\cdot 100.
$$

## Tecnologías y requisitos

- GNU/Linux, con instrucciones para Ubuntu y Debian.
- Bash, Git y Python 3.10 a 3.13 con `venv` y `pip`.
- NumPy para el generador y los cálculos vectorizados, Pandas para las tablas y los archivos CSV y Matplotlib para las gráficas. Las versiones se fijan en [requirements.txt](requirements.txt).
- `unittest` para las pruebas, incluido en la biblioteca estándar de Python.

## Estructura

```text
.
├── main.py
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
├── docs/
│   └── preguntas_control.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Instalación en Ubuntu o Debian

Instala las herramientas del sistema.

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip
```

Sustituye `URL_DEL_REPOSITORIO` por la URL definitiva de GitHub y `DIRECTORIO_CLONADO` por el nombre de la carpeta creada por Git.

```bash
git clone 'URL_DEL_REPOSITORIO'
cd 'DIRECTORIO_CLONADO'
```

Crea y activa un entorno virtual en la raíz del proyecto.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecución

Desde la raíz y con el entorno virtual activado, ejecuta el programa con la semilla predeterminada de 42.

```bash
python main.py
```

Para obtener otra muestra reproducible, indica un entero no negativo como semilla.

```bash
python main.py --semilla 2026
```

El modo predeterminado usa el backend Agg de Matplotlib y guarda los PNG incluso en sistemas sin sesión gráfica. Para abrir las gráficas en ventanas, utiliza una sesión gráfica compatible con Tk e instala el soporte de Tk para Python. Las ventanas se abren después de guardar los resultados.

```bash
sudo apt install -y python3-tk
python main.py --mostrar
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

Las pruebas verifican tamaño, intervalo abierto, semilla, cuantiles conocidos, tasas inválidas, finitud, medidas, errores y cercanía a los valores teóricos. Una prueba integral ejecuta el programa en una carpeta limpia y comprueba que los PNG sean legibles y que los dos CSV correspondan a la misma muestra uniforme.

## Archivos generados

El programa crea `resultados/` si hace falta y reemplaza los archivos de salida en cada ejecución. Los ejemplos incluidos corresponden a la semilla 42. Los CSV usan UTF-8, coma como separador y punto decimal.

| Archivo | Contenido |
| --- | --- |
| [histograma_uniforme.png](resultados/histograma_uniforme.png) | Histograma normalizado y referencia teórica de $U(0,1)$. |
| [histograma_exponencial.png](resultados/histograma_exponencial.png) | Histograma para $\lambda=0.5$ y curva de densidad teórica. |
| [comparacion_lambda.png](resultados/comparacion_lambda.png) | Histogramas normalizados de las tres tasas con los mismos intervalos. |
| [comparacion_estadistica.csv](resultados/comparacion_estadistica.csv) | Una fila por tasa, con las medidas experimentales, teóricas y los errores porcentuales. |
| [muestras_generadas.csv](resultados/muestras_generadas.csv) | 10 000 filas con el uniforme original y las tres transformaciones correspondientes. |

### Gráficas de ejemplo

![Histograma uniforme junto a la densidad teórica](resultados/histograma_uniforme.png)

![Histograma exponencial para lambda 0.5 con la densidad teórica](resultados/histograma_exponencial.png)

![Comparación de histogramas para lambda 0.5, 1.0 y 2.0](resultados/comparacion_lambda.png)

## Resultados con semilla 42

La media uniforme fue **0.497122** frente a **0.500000** y la varianza fue **0.083063** frente a **0.083333**. El histograma uniforme fluctúa alrededor de la densidad teórica de 1. En el caso exponencial con $\lambda=0.5$, las mayores densidades observadas se ubican en los primeros intervalos, tal como predice la curva teórica.

| Lambda | Media teórica | Media experimental | Varianza teórica | Varianza experimental | Error media (%) | Error varianza (%) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | 2.000000 | 1.987719 | 4.000000 | 4.064723 | 0.614071 | 1.618068 |
| 1.0 | 1.000000 | 0.993859 | 1.000000 | 1.016181 | 0.614071 | 1.618068 |
| 2.0 | 0.500000 | 0.496930 | 0.250000 | 0.254045 | 0.614071 | 1.618068 |

Al duplicar $\lambda$, se dividen por dos los valores de la muestra y su media, y por cuatro su varianza. La comparación de histogramas muestra cómo la densidad se concentra hacia cero al aumentar la tasa. Como las tres muestras se obtienen de los mismos uniformes, cada medida experimental y su referencia teórica se escalan por el mismo factor, de modo que sus errores porcentuales coinciden entre tasas.

## Conclusiones

La inversión de la acumulada produjo muestras cuya forma concuerda con la densidad exponencial y cuyas medidas se aproximan a las predicciones teóricas. Las pequeñas diferencias provienen de la variabilidad del muestreo. La semilla permite reproducirlas y la muestra uniforme compartida permite aislar el efecto de la tasa en la comparación.


