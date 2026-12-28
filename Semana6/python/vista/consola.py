"""Presentación e interacción de consola."""
from modelo.pruebas import decision


def leer_entero(mensaje, minimo, maximo):
    while True:
        try:
            n = int(input(mensaje))
            if minimo <= n <= maximo:
                return n
        except ValueError:
            pass
        print(f"Ingrese un entero entre {minimo} y {maximo}.")


def mostrar(semilla, estados, valores, chi, ks, segundos, pi, error):
    print(f"\nSemilla: {semilla} | N: {len(valores)} | generación: {segundos*1000:.3f} ms")
    print("Primeras 20 observaciones (se exporta la secuencia completa):")
    for i, (x, u) in enumerate(zip(estados[:20], valores[:20]), 1):
        print(f"{i:>3}  {x:>10}  {u:.12f}")
    print("\nCHI-CUADRADO: H0: U(0,1), alfa=0.05")
    print("Intervalo          O          E        Aporte")
    for j, (o, a) in enumerate(zip(chi.observadas, chi.aportes)):
        print(f"[{j/10:.1f}, {(j+1)/10:.1f}) {o:>9d} {chi.esperada:>10.2f} {a:>12.6f}")
    print(f"Chi²={chi.estadistico:.8f}; gl={chi.gl}; p={chi.p:.10g}; {decision(chi.p)}")
    print("\nKOLMOGOROV-SMIRNOV BILATERAL")
    print(f"D+={ks.d_mas:.10f}; D-={ks.d_menos:.10f}; D={ks.d:.10f}")
    print(f"p (distribución finita SciPy)={ks.p:.10g}; {decision(ks.p)}")
    print(f"p aproximado comparable a Java={ks.p_aprox:.10g}; {decision(ks.p_aprox)}")
    print(f"Pi estimado={pi:.8f}; error absoluto={error:.8f}")
