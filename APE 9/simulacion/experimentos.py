"""Organiza los ensayos, resume sus resultados y exporta los datos."""

import json
import platform
from dataclasses import asdict, dataclass
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd

from .aceptacion_rechazo import Resultado, simular
from .distribuciones import ALTERNATIVA, COMPLEMENTARIA, PRINCIPAL, UNIFORME, Objetivo, Propuesta
from .estadisticas import calcular_medidas

SEMILLA_PREDETERMINADA = 42
TAMANOS = (1000, 5000, 10000)
N_COMPARACION = 10000
M_PRINCIPAL = 2
M_COMPLEMENTARIA = 3
M_ALTERNATIVA = 4 / 3


@dataclass(frozen=True)
class Ensayo:
    """Resultado y parámetros de una simulación independiente."""

    id: str
    objetivo: Objetivo
    propuesta: Propuesta
    resultado: Resultado
    clave_flujo: tuple[int, ...]


@dataclass(frozen=True)
class Ejecucion:
    """Grupos de ensayos que componen la práctica."""

    semilla: int
    principal: tuple[Ensayo, ...]
    complementaria: tuple[Ensayo, ...]
    propuestas: tuple[Ensayo, ...]

    @property
    def ensayos(self) -> tuple[Ensayo, ...]:
        return self.principal + self.complementaria + self.propuestas


def ejecutar(semilla: int = SEMILLA_PREDETERMINADA) -> Ejecucion:
    """Asigna a cada ensayo un flujo PCG64 derivado de la semilla raíz."""
    escenarios = [
        *[(f"principal_{n}", n, PRINCIPAL, UNIFORME, M_PRINCIPAL) for n in TAMANOS],
        *[(f"complementaria_{n}", n, COMPLEMENTARIA, UNIFORME, M_COMPLEMENTARIA) for n in TAMANOS],
        ("propuestas_uniforme", N_COMPARACION, PRINCIPAL, UNIFORME, M_PRINCIPAL),
        ("propuestas_alternativa", N_COMPARACION, PRINCIPAL, ALTERNATIVA, M_ALTERNATIVA),
    ]
    flujos = np.random.SeedSequence(semilla).spawn(len(escenarios))
    ensayos = []
    for (identificador, n, objetivo, propuesta, m), flujo in zip(escenarios, flujos, strict=True):
        generador = np.random.Generator(np.random.PCG64(flujo))
        resultado = simular(n, objetivo, propuesta, m, generador)
        ensayos.append(Ensayo(identificador, objetivo, propuesta, resultado, flujo.spawn_key))

    cantidad_tamanos = len(TAMANOS)
    return Ejecucion(
        semilla,
        tuple(ensayos[:cantidad_tamanos]),
        tuple(ensayos[cantidad_tamanos : 2 * cantidad_tamanos]),
        tuple(ensayos[2 * cantidad_tamanos :]),
    )


def _resumen(ensayo: Ensayo) -> dict:
    r = ensayo.resultado
    return {
        "experimento": ensayo.id,
        "objetivo": ensayo.objetivo.nombre,
        "propuesta": ensayo.propuesta.nombre,
        "m": r.m,
        "candidatos": r.generados,
        "aceptados": r.aceptados,
        "rechazados": r.rechazados,
        "eficiencia_experimental_pct": r.eficiencia_experimental,
        "eficiencia_teorica_pct": r.eficiencia_teorica,
        "diferencia_absoluta_pp": abs(r.eficiencia_experimental - r.eficiencia_teorica),
    }


def preparar_tablas(ejecucion: Ejecucion) -> dict[str, pd.DataFrame]:
    """Devuelve las tablas para la presentación y los archivos CSV."""
    medidas = []
    for ensayo in ejecucion.ensayos:
        r = ensayo.resultado
        medidas.append(
            {
                "experimento": ensayo.id,
                "aceptados": r.aceptados,
                **asdict(calcular_medidas(r.x[r.aceptado], ensayo.objetivo)),
            }
        )
    return {
        "resultados_principal": pd.DataFrame(_resumen(ensayo) for ensayo in ejecucion.principal),
        "resultados_complementaria": pd.DataFrame(
            _resumen(ensayo) for ensayo in ejecucion.complementaria
        ),
        "comparacion_propuestas": pd.DataFrame(_resumen(ensayo) for ensayo in ejecucion.propuestas),
        "comparacion_estadistica": pd.DataFrame(medidas),
    }


def _tabla_muestras(ensayo: Ensayo) -> pd.DataFrame:
    r = ensayo.resultado
    return pd.DataFrame(
        {
            "experimento": ensayo.id,
            "objetivo": ensayo.objetivo.nombre,
            "propuesta": ensayo.propuesta.nombre,
            "candidatos": r.generados,
            "numero_candidato": np.arange(1, r.generados + 1),
            "x": r.x,
            "u": r.u,
            "razon_aceptacion": r.razon,
            "estado": np.where(r.aceptado, "aceptado", "rechazado"),
        }
    )


def exportar_tablas(
    ejecucion: Ejecucion, tablas: dict[str, pd.DataFrame], salida: Path
) -> None:
    """Escribe los resúmenes, todas las decisiones y los parámetros de reproducción."""
    salida.mkdir(parents=True, exist_ok=True)
    for nombre, tabla in tablas.items():
        tabla.to_csv(salida / f"{nombre}.csv", index=False, lineterminator="\n")
    muestras = pd.concat([_tabla_muestras(ensayo) for ensayo in ejecucion.ensayos], ignore_index=True)
    muestras.to_csv(salida / "muestras_generadas.csv", index=False, lineterminator="\n")

    configuracion = {
        "semilla": ejecucion.semilla,
        "tamanos_simulaciones": TAMANOS,
        "candidatos_por_propuesta": N_COMPARACION,
        "generador": "PCG64",
        "esquema_flujos": "SeedSequence.spawn; en cada flujo se genera X antes que U",
        "soporte": [0, 1],
        "ddof": 0,
        "metodo_ks": "exact",
        "versiones": {
            "python": platform.python_version(),
            **{nombre: version(nombre) for nombre in ("numpy", "scipy", "pandas", "matplotlib")},
        },
        "ensayos": [
            {
                "experimento": ensayo.id,
                "objetivo": ensayo.objetivo.nombre,
                "f_x": ensayo.objetivo.formula,
                "propuesta": ensayo.propuesta.nombre,
                "g_x": ensayo.propuesta.formula,
                "m": ensayo.resultado.m,
                "candidatos": ensayo.resultado.generados,
                "clave_flujo": ensayo.clave_flujo,
            }
            for ensayo in ejecucion.ensayos
        ],
    }
    with (salida / "configuracion.json").open("w", encoding="utf-8", newline="\n") as archivo:
        json.dump(configuracion, archivo, indent=2, ensure_ascii=False)
        archivo.write("\n")
