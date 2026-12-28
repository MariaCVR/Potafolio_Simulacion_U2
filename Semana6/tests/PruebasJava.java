import modelo.LCG;
import modelo.Pruebas;
import java.util.Arrays;

public class PruebasJava {
    private static void cerca(double a,double b,double tolerancia){
        if(Math.abs(a-b)>tolerancia || !Double.isFinite(a))throw new AssertionError(a+" != "+b);
    }
    public static void main(String[] args){
        var m=LCG.generar(12345,10000);
        long[] ref={87628868,71072467,2332836374L,2726892157L,3908547000L};
        if(!Arrays.equals(Arrays.copyOf(m.estados(),5),ref))throw new AssertionError("LCG");
        var chi=Pruebas.chiCuadrado(m.valores());
        cerca(chi.estadistico(),14.16,1e-12);
        cerca(chi.p(),0.1167464640,1e-10);
        var ks=Pruebas.kolmogorovSmirnov(m.valores());
        cerca(ks.d(),0.0059602059,1e-10);
        cerca(ks.pAprox(),0.8685666387,1e-10);
        cerca(LCG.estimarPi(m.valores()).estimado(),3.1656,1e-12);
        double[] malos=new double[100];Arrays.fill(malos,0.1);
        if(!Pruebas.decision(Pruebas.chiCuadrado(malos).p()).equals("Rechazar H0") ||
           !Pruebas.decision(Pruebas.kolmogorovSmirnov(malos).pAprox()).equals("Rechazar H0"))
            throw new AssertionError("Rechazo esperado");
        if(!Pruebas.decision(.05).equals("No rechazar H0"))throw new AssertionError("Umbral");
        System.out.println("Pruebas Java correctas: LCG, chi², KS, pi y decisiones.");
    }
}
