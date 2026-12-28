package vista;
import java.util.Locale;
import java.util.Scanner;
import modelo.LCG;
import modelo.Pruebas;

public final class Consola {
    public static long leer(Scanner entrada,String mensaje,long min,long max){
        while(true){
            System.out.print(mensaje);
            if(!entrada.hasNextLine()) throw new java.util.NoSuchElementException();
            try {
                long n=Long.parseLong(entrada.nextLine().trim());
                if(n>=min&&n<=max)return n;
            }catch(NumberFormatException e){ /* repetir solicitud */ }
            System.out.printf("Ingrese un entero entre %d y %d.%n",min,max);
        }
    }
    public static void mostrar(long semilla,LCG.Muestra m,Pruebas.Chi chi,Pruebas.KS ks,double tiempo,LCG.Pi pi){
        System.out.printf(Locale.ROOT,"%nSemilla: %d | N: %d | generación: %.3f ms%n",semilla,m.valores().length,tiempo*1000);
        System.out.println("Primeras 20 observaciones (CSV completo):");
        for(int i=0;i<Math.min(20,m.estados().length);i++)
            System.out.printf(Locale.ROOT,"%3d %10d %.12f%n",i+1,m.estados()[i],m.valores()[i]);
        System.out.println("\nCHI-CUADRADO: H0: U(0,1), alfa=0.05\nIntervalo          O          E        Aporte");
        for(int j=0;j<10;j++)System.out.printf(Locale.ROOT,"[%.1f, %.1f) %9d %10.2f %12.6f%n",
            j/10.0,(j+1)/10.0,chi.observadas()[j],chi.esperada(),chi.aportes()[j]);
        System.out.printf(Locale.ROOT,"Chi²=%.8f; gl=%d; p=%.10g; %s%n",chi.estadistico(),chi.gl(),chi.p(),Pruebas.decision(chi.p()));
        System.out.printf(Locale.ROOT,"%nKOLMOGOROV-SMIRNOV BILATERAL%nD+=%.10f; D-=%.10f; D=%.10f%n",
            ks.dMas(),ks.dMenos(),ks.d());
        System.out.printf(Locale.ROOT,"p aproximado=%.10g; %s%n",ks.pAprox(),Pruebas.decision(ks.pAprox()));
        System.out.printf(Locale.ROOT,"Pi estimado=%.8f; error absoluto=%.8f%n",pi.estimado(),pi.error());
    }
}
