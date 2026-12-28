"""Pruebas unitarias y referencias de SciPy.
Desde Semana6: python -m unittest discover -s tests -v
"""
import sys
from pathlib import Path
import unittest
import numpy as np
from scipy import stats
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"python"))
from modelo.lcg import generar, estimar_pi, huella, M
from modelo.pruebas import chi_cuadrado, kolmogorov_smirnov, p_ks_aprox, decision

class Pruebas(unittest.TestCase):
    def test_estados_conocidos(self):
        x,u=generar(12345,1000)
        np.testing.assert_array_equal(x[:5],[87628868,71072467,2332836374,2726892157,3908547000])
        np.testing.assert_array_equal(u,x.astype(float)/M)
    def test_reproducibilidad(self):
        x,_=generar(54321,1000)
        y,_=generar(54321,1000)
        z,_=generar(12345,1000)
        self.assertEqual(huella(x),huella(y))
        self.assertNotEqual(huella(x),huella(z))
    def test_limites(self):
        for semilla in [0,M-1]:
            _,u=generar(semilla,50)
            self.assertTrue(np.all((u>=0)&(u<1)))
        for s,n in [(-1,50),(M,50),(1,49),(1,1000001)]:
            with self.assertRaises(ValueError): generar(s,n)
    def test_chi_referencia(self):
        _,u=generar(12345,10000)
        c=chi_cuadrado(u)
        ref=stats.chisquare(c.observadas)
        self.assertEqual(c.observadas.sum(),10000)
        self.assertAlmostEqual(c.estadistico,14.16)
        self.assertAlmostEqual(c.p,ref.pvalue,places=14)
    def test_intervalos(self):
        c=chi_cuadrado(np.repeat(np.arange(10)/10,5))
        np.testing.assert_array_equal(c.observadas,[5]*10)
        self.assertEqual(c.p,1)
    def test_ks_referencia(self):
        _,u=generar(12345,10000)
        k=kolmogorov_smirnov(u)
        ref=stats.kstest(u,"uniform",method="exact")
        self.assertAlmostEqual(k.d,ref.statistic,places=14)
        self.assertAlmostEqual(k.p,ref.pvalue,places=12)
        self.assertAlmostEqual(k.d,0.0059602059006691,places=10)
    def test_ks_rechazo(self):
        u=np.full(100,0.1)
        self.assertEqual(decision(kolmogorov_smirnov(u).p),"Rechazar H0")
        self.assertEqual(decision(chi_cuadrado(u).p),"Rechazar H0")
    def test_p_aproximado(self):
        for d in [.001,.01,.02,.05,.5]:
            self.assertTrue(0<=p_ks_aprox(10000,d)<=1)
        self.assertEqual(decision(.05),"No rechazar H0")
    def test_pi(self):
        _,u=generar(12345,10000)
        pi,e=estimar_pi(u)
        self.assertAlmostEqual(pi,3.1656)
        self.assertAlmostEqual(e,abs(pi-np.pi))
    def test_datos_invalidos(self):
        for u in [np.ones(50),np.full(50,np.nan),np.zeros(49)]:
            with self.assertRaises(ValueError): chi_cuadrado(u)
            with self.assertRaises(ValueError): kolmogorov_smirnov(u)

if __name__=="__main__": unittest.main()
