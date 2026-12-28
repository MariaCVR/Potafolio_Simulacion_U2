"""Compara los CSV de ambos lenguajes y prepara las tablas de entrega.
Ejecutar desde Semana6: python comparar.py --semilla 12345 --n 10000
"""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np

RAIZ=Path(__file__).resolve().parent/"resultados"

def comparar(semilla,n):
    nombre=f"secuencia_s{semilla}_n{n}.csv"
    py=pd.read_csv(RAIZ/"python"/nombre,float_precision="round_trip")
    ja=pd.read_csv(RAIZ/"java"/nombre,float_precision="round_trip")
    if len(py)!=n or len(ja)!=n or not np.array_equal(py.i,ja.i):
        raise ValueError("Longitudes o índices diferentes.")
    x=py.X.to_numpy()==ja.X.to_numpy()
    u=py.U.to_numpy()==ja.U.to_numpy()
    error=float(np.abs(py.U-ja.U).max())
    resumen=pd.DataFrame([{"semilla":semilla,"N":n,"coincidencias_X":int(x.sum()),
        "coincidencias_U":int(u.sum()),"max_error_U":error,"coincidencia_pct":100*np.count_nonzero(x&u)/n}])
    resumen.to_csv(RAIZ/f"comparacion_s{semilla}_n{n}.csv",index=False)
    tabla=pd.DataFrame({"i":py.i,"X_python":py.X,"X_java":ja.X,"U_python":py.U,"U_java":ja.U,"coincide":x&u})
    tabla.head(20).to_csv(RAIZ/f"primeras20_s{semilla}_n{n}.csv",index=False)
    print(resumen.to_string(index=False))
    if not np.all(x&u):
        raise AssertionError("Las secuencias no coinciden.")
    archivos=[RAIZ/l/f"rendimiento_s{semilla}.csv" for l in ["python","java"]]
    if all(p.exists() for p in archivos):
        p,j=[pd.read_csv(a) for a in archivos]
        b=p.merge(j,on=["semilla","N"],suffixes=("_python","_java"),validate="one_to_one")
        if len(b)!=4 or set(b.N)!={1000,10000,100000,1000000}:
            raise ValueError("Faltan tamaños en las mediciones.")
        b["misma_huella"]=b.sha256_python==b.sha256_java
        for campo in ["pi","error_pi","chi2","D","p_chi","p_ks_aprox"]:
            np.testing.assert_allclose(b[campo+"_python"],b[campo+"_java"],rtol=1e-10,atol=1e-13)
        assert b.misma_huella.all()
        campos=["semilla","N","pi_python","error_pi_python","chi2_python","D_python","tiempo_ms_python","tiempo_ms_java","misma_huella"]
        t=b[campos].rename(columns={"pi_python":"pi_estimado","error_pi_python":"error_absoluto_pi",
                                 "chi2_python":"chi2","D_python":"D"})
        t.to_csv(RAIZ/f"tabla_rendimiento_s{semilla}.csv",index=False)
        print(t.to_string(index=False))

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--semilla",type=int,default=12345)
    a.add_argument("--n",type=int,default=10000)
    args=a.parse_args()
    comparar(args.semilla,args.n)
