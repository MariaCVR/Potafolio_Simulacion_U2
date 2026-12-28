"""Orquesta generación, validación, exportación y rendimiento."""
import csv
from pathlib import Path
from statistics import median
from time import perf_counter
from modelo.lcg import generar, huella, estimar_pi
from modelo.pruebas import chi_cuadrado, kolmogorov_smirnov, decision
from vista.consola import mostrar
from vista.graficas import guardar

RAIZ = Path(__file__).resolve().parents[2]
RESULTADOS = RAIZ/"resultados"/"python"
TAMANOS = (1000, 10_000, 100_000, 1_000_000)


def escribir(nombre, columnas, filas):
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    with (RESULTADOS/nombre).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(columnas)
        w.writerows(filas)


def ejecutar(semilla, n, graficas=True):
    t = perf_counter()
    estados, u = generar(semilla, n)
    segundos = perf_counter()-t
    chi, ks = chi_cuadrado(u), kolmogorov_smirnov(u)
    pi, error = estimar_pi(u)
    mostrar(semilla, estados, u, chi, ks, segundos, pi, error)
    ident = f"s{semilla}_n{n}"
    escribir(f"secuencia_{ident}.csv", ["i","X","U"],
             ((i, int(x), format(v, ".17g")) for i,(x,v) in enumerate(zip(estados,u),1)))
    escribir(f"frecuencias_{ident}.csv", ["intervalo","O","E","aporte"],
             ((f"[{j/10:.1f};{(j+1)/10:.1f})", int(o), chi.esperada,a)
              for j,(o,a) in enumerate(zip(chi.observadas,chi.aportes))))
    escribir(f"ks_detalle_{ident}.csv", ["i","x_ordenado","Fn","F","D_mas_i","D_menos_i"],
             ((i, x, i/n, x, i/n-x, x-(i-1)/n) for i,x in enumerate(ks.ordenados,1)))
    escribir(f"pruebas_{ident}.csv", ["semilla","N","chi2","gl","p_chi","decision_chi",
             "D_mas","D_menos","D","p_ks","metodo_p_ks","decision_ks","p_ks_aprox","pi","error_pi","tiempo_s","sha256"],
             [[semilla,n,chi.estadistico,chi.gl,chi.p,decision(chi.p),ks.d_mas,ks.d_menos,
               ks.d,ks.p,"finito_scipy",decision(ks.p),ks.p_aprox,pi,error,segundos,huella(estados)]])
    if graficas:
        guardar(RAIZ/"graficas",semilla,chi,ks)
    print(f"CSV guardados en {RESULTADOS}")


def rendimiento(semilla):
    filas=[]
    # Calentamiento sin cronómetro; tres repeticiones completas de generación.
    generar(semilla, 10_000)
    for n in TAMANOS:
        tiempos=[]
        for _ in range(3):
            t=perf_counter()
            estados,u=generar(semilla,n)
            tiempos.append(perf_counter()-t)
        chi,ks=chi_cuadrado(u),kolmogorov_smirnov(u)
        pi,error=estimar_pi(u)
        tiempo=median(tiempos)
        filas.append([semilla,n,pi,error,chi.estadistico,ks.d,chi.p,ks.p_aprox,tiempo,tiempo*1000,huella(estados)])
        print(f"N={n:>8} | pi={pi:.8f} | error={error:.8f} | {tiempo*1000:.3f} ms")
    escribir(f"rendimiento_s{semilla}.csv",["semilla","N","pi","error_pi","chi2","D","p_chi","p_ks_aprox","tiempo_s","tiempo_ms","sha256"],filas)
