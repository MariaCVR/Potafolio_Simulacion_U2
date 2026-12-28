"""Punto de entrada CLI o menú de la práctica 06."""
import argparse
from modelo.lcg import M, SEMILLA_INICIAL, N_INICIAL, N_MIN, N_MAX
from controlador.controlador import ejecutar, rendimiento
from vista.consola import leer_entero


def main():
    parser = argparse.ArgumentParser(description="APE06: LCG, Chi-cuadrado y KS")
    parser.add_argument("--semilla", type=int, default=SEMILLA_INICIAL)
    parser.add_argument("--n", type=int, default=N_INICIAL)
    grupo=parser.add_mutually_exclusive_group()
    grupo.add_argument("--ejecutar", action="store_true")
    grupo.add_argument("--rendimiento", action="store_true")
    parser.add_argument("--sin-graficas", action="store_true")
    args=parser.parse_args()
    semilla,n=args.semilla,args.n
    if not 0 <= semilla < M or not N_MIN <= n <= N_MAX:
        parser.error(f"Semilla: 0..{M-1}; N: {N_MIN}..{N_MAX}")
    if args.ejecutar:
        ejecutar(semilla,n,not args.sin_graficas)
    elif args.rendimiento:
        rendimiento(semilla)
    else:
        while True:
            print(f"\nAPE06 | Semilla={semilla} | N={n}\n1. Generar, validar y exportar\n2. Cambiar semilla\n3. Cambiar N\n4. Rendimiento\n5. Salir")
            op=leer_entero("Opción: ",1,5)
            if op==1: ejecutar(semilla,n,not args.sin_graficas)
            elif op==2: semilla=leer_entero("Semilla: ",0,M-1)
            elif op==3: n=leer_entero("N: ",N_MIN,N_MAX)
            elif op==4: rendimiento(semilla)
            else: break


if __name__=="__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")
