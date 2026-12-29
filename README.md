<div align="center">

# Portafolio de Simulación · Unidad 2

**Generación de números pseudoaleatorios y de variables aleatorias**

Universidad Nacional de Loja · FEIRNNR · Carrera de Computación

**Quinto ciclo — 5A**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-17%2B-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3776AB?style=flat-square)

[Descripción](#1-descripción) · [Prácticas](#2-prácticas) · [Ejecución](#4-instalación-y-ejecución) · [Resultados](#5-resultados-destacados) · [Conclusiones](#6-conclusiones)

</div>

---

## Contenido

- [1. Descripción](#1-descripción)
- [2. Prácticas](#2-prácticas)
- [3. Estructura del repositorio](#3-estructura-del-repositorio)
- [4. Instalación y ejecución](#4-instalación-y-ejecución)
- [5. Resultados destacados](#5-resultados-destacados)
- [6. Conclusiones](#6-conclusiones)
- [7. Autoría](#7-autoría)

---

## 1. Descripción

Este portafolio reúne las Actividades Práctico-Experimentales de la Unidad 2 de Simulación. Recorre desde la generación de números pseudoaleatorios y su validación estadística hasta la simulación Monte Carlo y la generación de variables aleatorias.

---

## 2. Prácticas

| APE | Tema | Lenguajes | Documentación |
| :---: | --- | --- | --- |
| 05 | Generador Congruencial Lineal | Python, Java | [Ver](APE05/README.md) |
| 06 | Pruebas Chi-cuadrado y Kolmogórov-Smirnov | Python, Java | [Ver](Semana6/README.md) |
| 07 | Método de Monte Carlo | Python, Java | [Python](APE%207%20Python/README.md) · [Java](APE%207%20JAVA/README.md) |
| 08 | Método de la Transformada Inversa | Python | [Ver](APE%208/README.md) |
| 09 | Método de aceptación-rechazo | Python | [Ver](APE%209/README.md) |
| 10 | Distribuciones de probabilidad | Python | [Ver](APE10/README.md) |

```mermaid
flowchart LR
    A[APE 05: Generar] --> B[APE 06: Validar]
    B --> C[APE 07: Monte Carlo]
    C --> D[APE 08: Transformada Inversa]
    D --> E[APE 09: Aceptación-rechazo]
    E --> F[APE 10: Distribuciones]
```

---

## 3. Estructura del repositorio

```text
Potafolio_Simulacion_U2/
├── APE05/
├── Semana6/          # APE 06
├── APE 7 Python/
├── APE 7 JAVA/
├── APE 8/
├── APE 9/
├── APE10/
└── README.md
```

---

## 4. Instalación y ejecución

### Requisitos

- Git
- Python 3.12
- JDK 17 o superior (APE 05, 06 y 07)

### Clonar el repositorio

```bash
git clone https://github.com/MariaCVR/Potafolio_Simulacion_U2.git
cd Potafolio_Simulacion_U2
```

### Ejecutar una práctica

Entra a la carpeta, prepara su entorno e inicia el programa. La instalación detallada y los comandos de Java están en el README de cada práctica.

| APE | Carpeta | Comando en Python |
| :---: | --- | --- |
| 05 | `APE05` | `python python/main.py` |
| 06 | `Semana6` | `python python/main.py` |
| 07 | `APE 7 Python` | `python main.py` |
| 08 | `APE 8` | `python main.py` |
| 09 | `APE 9` | `python main.py` |
| 10 | `APE10` | `python Main.py` |

---

## 5. Resultados destacados

| APE | Resultado principal |
| :---: | --- |
| 05 | Python y Java producen la misma secuencia (100 % de coincidencia). |
| 06 | Con semilla 12345 y N = 10 000 no se rechaza la uniformidad. |
| 07 | Con 1 000 000 de puntos en Python, π ≈ 3,142436. |
| 08 | Con λ = 0,5 el error de la media es 0,61 %. |
| 09 | Eficiencia de 50,05 % para 2x y 33,21 % para 3x² (N = 10 000). |
| 10 | Nueve distribuciones con errores de media y varianza inferiores al 2 %. |

---

## 6. Conclusiones

- Las semillas fijas permiten reproducir las secuencias y los resultados de cada simulación.
- Un generador debe validarse estadísticamente antes de usarlo en un modelo.
- Más muestras reducen el error esperado, aunque no garantizan una mejor corrida individual.
- El método de generación depende de la distribución: la transformada inversa requiere invertir la acumulada y aceptación-rechazo necesita una propuesta adecuada.

---

## 7. Autoría

**Estudiante:** María del Cisne Valarezo Román

**Docente:** Ing. José O. Guamán Q.

Algunas prácticas fueron grupales; sus integrantes constan en el informe correspondiente.

<div align="center">

**Universidad Nacional de Loja · Carrera de Computación · 2026**

[Volver al inicio](#portafolio-de-simulación--unidad-2)

</div>
