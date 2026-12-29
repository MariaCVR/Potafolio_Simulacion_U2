<div align="center">

# Estimación del número π mediante el método Monte Carlo

**APE 007 · Simulación · Unidad 2**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Java](https://img.shields.io/badge/Java-17%2B-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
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
| Lenguaje | Java |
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

En Java, el valor de referencia se obtiene mediante la constante `Math.PI`.

---

## 4. Metodología de simulación

El experimento sigue el procedimiento descrito a continuación:

1. Se inicializa el generador pseudoaleatorio con la semilla 42.
2. Se establece el conjunto de tamaños de muestra: 1 000, 10 000, 100 000 y 1 000 000.
3. Para cada tamaño de muestra se generan dos coordenadas aleatorias, x e y, por cada punto.
4. Se evalúa la condición \(x^2+y^2\leq1\) y se incrementa el contador de puntos interiores cuando corresponde.
5. Se calcula la aproximación de π y su error absoluto.
6. Se mide el tiempo empleado en la simulación en milisegundos.
7. Se muestran los resultados en una tabla.
8. Para la muestra de 10 000 puntos se conservan las coordenadas y la clasificación de cada punto para construir la gráfica.

La semilla se reinicializa para cada tamaño de muestra. Por ello, las ejecuciones utilizan el mismo inicio de secuencia pseudoaleatoria, aunque procesan cantidades diferentes de puntos. El tiempo medido puede variar según el equipo y las condiciones de ejecución.

---

## 5. Arquitectura

El proyecto utiliza la arquitectura **Modelo–Vista–Controlador (MVC)** para separar la lógica de simulación, la coordinación del experimento y la presentación de resultados.

```mermaid
flowchart TD
    A[Main.java] --> B[MonteCarloController]
    B --> C[MonteCarloModel]
    C --> D[Generación de coordenadas aleatorias]
    D --> E[Evaluación x² + y² ≤ 1]
    E --> F[Conteo de puntos interiores]
    F --> G[Estimación de π y error absoluto]
    G --> H[ResultadoSimulacion]
    H --> B
    B --> I[MonteCarloView]
    I --> J[Tabla de resultados]
    I --> K[Gráfica de dispersión PNG]
```

### Estructura del código

```text
APE 7 JAVA/
├── controlador/
│   └── MonteCarloController.java
├── modelo/
│   ├── MonteCarloModel.java
│   └── ResultadoSimulacion.java
├── vista/
│   └── MonteCarloView.java
├── grafica_montecarlo_java.png
├── Main.java
└── README.md
```

| Componente | Responsabilidad |
| --- | --- |
| [Main.java](Main.java) | Define los tamaños de muestra, crea los objetos y pone en marcha el experimento. |
| [modelo/MonteCarloModel.java](modelo/MonteCarloModel.java) | Genera los puntos aleatorios, determina cuáles están dentro del cuarto de círculo y calcula π, el error y el tiempo. |
| [modelo/ResultadoSimulacion.java](modelo/ResultadoSimulacion.java) | Almacena los resultados numéricos y, cuando se solicita, los arreglos de coordenadas y clasificación. |
| [controlador/MonteCarloController.java](controlador/MonteCarloController.java) | Ejecuta las simulaciones para cada tamaño de muestra y coordina la presentación. |
| [vista/MonteCarloView.java](vista/MonteCarloView.java) | Imprime la tabla y construye la imagen de dispersión. |

---

## 6. Instalación y ejecución
### Instalación del JDK 17

Para compilar y ejecutar el proyecto es necesario instalar el Java Development Kit (JDK), que incluye las herramientas `java` y `javac`.

#### Windows

1. Ingresar a la página oficial de Java o Eclipse Temurin: https://adoptium.net/
2. Seleccionar la versión JDK 17 para Windows.
3. Descargar el instalador correspondiente a la arquitectura del equipo (x64).
4. Ejecutar el instalador y completar el proceso de instalación.
5. Verificar que Java se encuentre correctamente instalado.

También se puede instalar desde PowerShell utilizando:

```powershell
winget install EclipseAdoptium.Temurin.17.JDK
```

Cerrar y volver a abrir la terminal para actualizar las variables de entorno.

Comprobar la instalación:

```powershell
java -version
javac -version
```

Ambos comandos deben mostrar la versión 17 o superior.

#### Ubuntu / Linux

Abrir una terminal y actualizar los repositorios:

```bash
sudo apt update
```

Instalar el JDK 17:

```bash
sudo apt install openjdk-17-jdk -y
```

Verificar la instalación:

```bash
java -version
javac -version
```

Si existen varias versiones de Java instaladas, se puede seleccionar la versión deseada mediante:

```bash
sudo update-alternatives --config java
sudo update-alternatives --config javac
```

### Compilación y ejecución en Windows

Abrir PowerShell dentro de la carpeta `APE 7 JAVA`.

**1. Crear la carpeta de compilación:**

```powershell
New-Item -ItemType Directory -Force -Path out
```

**2. Compilar los archivos Java:**

```powershell
$fuentes = Get-ChildItem -Path controlador,modelo,vista -Filter *.java -Recurse | ForEach-Object { $_.FullName }
javac -d out Main.java $fuentes
```

**3. Ejecutar el programa:**

```powershell
java -cp out Main
```

### Compilación y ejecución en Ubuntu / Linux

Abrir una terminal dentro de la carpeta `APE 7 JAVA`.

**1. Crear la carpeta de compilación:**

```bash
mkdir -p out
```

**2. Compilar los archivos Java:**

```bash
javac -d out Main.java controlador/*.java modelo/*.java vista/*.java
```

**3. Ejecutar el programa:**

```bash
java -cp out Main
```

Al finalizar la ejecución, se mostrarán los resultados de la simulación en la terminal y se generará la gráfica `grafica_montecarlo_java.png`.

### Configuración

Los tamaños de muestra y el tamaño usado para la gráfica se encuentran en `Main.java`:

```java
int[] muestras = {1000, 10000, 100000, 1000000};
controlador.ejecutarExperimento(muestras, 10000);
```

La semilla se establece al crear el modelo:

```java
MonteCarloModel modelo = new MonteCarloModel(42L);
```

---

### Solución de problemas frecuentes

| Problema | Posible solución |
| --- | --- |
| `java is not recognized` o `java: command not found` | Verificar que el JDK esté instalado y que Java esté agregado a la variable PATH. |
| `javac is not recognized` | Comprobar que se instaló el JDK y no solamente el entorno de ejecución JRE. |
| `error: file not found` | Verificar que la terminal se encuentre dentro de la carpeta del proyecto y que las rutas de los archivos sean correctas. |
| `Could not find or load main class Main` | Comprobar que se compiló el proyecto y que se utiliza correctamente el directorio `out` en el classpath. |
| `cannot find symbol` | Revisar los nombres de clases, métodos, atributos e importaciones. |
| `package does not exist` | Verificar que los paquetes declarados coincidan con la estructura de directorios. |
| No aparece la gráfica PNG | Comprobar que el programa se ejecutó correctamente y que la carpeta tiene permisos de escritura. |

**Recomendación:** Antes de ejecutar el proyecto, verificar la versión de Java, la ubicación de los archivos y que todos los componentes del proyecto se encuentren dentro de sus respectivas carpetas.

## 7. Resultados

### 7.1. Tabla comparativa

Al ejecutar el programa se obtiene una tabla con las siguientes columnas:

| Columna | Descripción |
| --- | --- |
| N | Cantidad de puntos generados en la simulación. |
| Pi Estimado | Aproximación de π obtenida mediante Monte Carlo. |
| Error Absoluto | Diferencia absoluta entre `Math.PI` y el valor estimado. |
| Tiempo Java (ms) | Tiempo empleado en la ejecución de esa simulación, expresado en milisegundos. |

Los valores numéricos se calculan durante la ejecución y se imprimen directamente en la terminal. El tiempo depende del equipo, de la carga del sistema y del entorno de ejecución; por ello, no se fija como un valor permanente en este documento.

### 7.2. Análisis de los resultados

El experimento permite observar cómo cambia la estimación de π al incrementar la cantidad de puntos generados. Con muestras mayores se dispone de más observaciones para aproximar la proporción geométrica del cuarto de círculo.

Sin embargo, el método es probabilístico: una muestra más grande no garantiza que cada ejecución individual tenga un error menor que la anterior. La semilla fija permite repetir la secuencia pseudoaleatoria bajo las mismas condiciones de implementación.

---

## 8. Visualización

La vista genera una gráfica cuadrada de 750 × 750 píxeles utilizando los 10 000 puntos de la simulación seleccionada.

- **Puntos azules:** coordenadas que cumplen \(x^2+y^2\leq1\), ubicadas dentro del cuarto de círculo.
- **Puntos naranjas:** coordenadas que no cumplen la condición, ubicadas fuera del cuarto de círculo.
- **Ejes:** representan los valores de x e y entre 0 y 1.
- **Cuadrícula:** facilita la lectura de las posiciones.
- **Leyenda:** identifica los puntos interiores y exteriores.

### Gráfica generada

![Gráfica del método Monte Carlo implementado en Java](grafica_montecarlo_java.png)

La imagen se genera automáticamente al ejecutar el programa. Si no aparece en el repositorio, primero se debe compilar y ejecutar la aplicación.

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
- La condición \(x^2+y^2\leq1\) permite clasificar cada punto de forma directa y determinar la cantidad de observaciones interiores.
- La gráfica facilita la interpretación visual de la distribución de puntos dentro y fuera del cuarto de círculo.
- La arquitectura MVC organiza el programa en componentes con responsabilidades diferenciadas y facilita su mantenimiento.

---

## 11. Referencias y equipo

**Fuente académica:** Guía de Actividades Práctico-Experimentales Nro. 007, asignatura Simulación, Unidad 2, Universidad Nacional de Loja.


**Repositorio del portafolio:** [Potafolio_Simulacion_U2](https://github.com/MariaCVR/Potafolio_Simulacion_U2)

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#estimación-del-número-π-mediante-el-método-monte-carlo)

</div>
