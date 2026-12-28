package controlador;
import modelo.LCG;
import modelo.Pruebas;
import vista.Consola;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

public final class Controlador {
    private static final Path RESULTADOS=Path.of("resultados","java");
    private static final int[] TAMANOS={1000,10000,100000,1000000};

    private static BufferedWriter archivo(String nombre,String cabecera) throws IOException{
        Files.createDirectories(RESULTADOS);
        BufferedWriter w=Files.newBufferedWriter(RESULTADOS.resolve(nombre),StandardCharsets.UTF_8);
        w.write(cabecera);w.newLine();return w;
    }

    private static void fila(BufferedWriter w,Object... datos) throws IOException{
        for(int i=0;i<datos.length;i++){
            if(i>0)w.write(",");
            w.write(String.valueOf(datos[i]));
        }
        w.newLine();
    }

    public static void ejecutar(long semilla,int n) throws IOException{
        long inicio=System.nanoTime();
        LCG.Muestra m=LCG.generar(semilla,n);
        double t=(System.nanoTime()-inicio)/1e9;
        Pruebas.Chi chi=Pruebas.chiCuadrado(m.valores());
        Pruebas.KS ks=Pruebas.kolmogorovSmirnov(m.valores());
        LCG.Pi pi=LCG.estimarPi(m.valores());
        Consola.mostrar(semilla,m,chi,ks,t,pi);
        String ident="s"+semilla+"_n"+n;
        try(BufferedWriter w=archivo("secuencia_"+ident+".csv","i,X,U")){
            for(int i=0;i<n;i++)fila(w,i+1,m.estados()[i],m.valores()[i]);
        }
        try(BufferedWriter w=archivo("frecuencias_"+ident+".csv","intervalo,O,E,aporte")){
            for(int j=0;j<10;j++)fila(w,String.format(Locale.ROOT,"[%.1f;%.1f)",j/10.0,(j+1)/10.0),chi.observadas()[j],chi.esperada(),chi.aportes()[j]);
        }
        try(BufferedWriter w=archivo("ks_detalle_"+ident+".csv","i,x_ordenado,Fn,F,D_mas_i,D_menos_i")){
            for(int i=0;i<n;i++){
                double x=ks.ordenados()[i],fn=(i+1)/(double)n;
                fila(w,i+1,x,fn,x,fn-x,x-i/(double)n);
            }
        }
        try(BufferedWriter w=archivo("pruebas_"+ident+".csv","semilla,N,chi2,gl,p_chi,decision_chi,D_mas,D_menos,D,p_ks,metodo_p_ks,decision_ks,p_ks_aprox,pi,error_pi,tiempo_s,sha256")){
            fila(w,semilla,n,chi.estadistico(),chi.gl(),chi.p(),Pruebas.decision(chi.p()),ks.dMas(),ks.dMenos(),ks.d(),ks.pAprox(),"asintotico_corregido",Pruebas.decision(ks.pAprox()),ks.pAprox(),pi.estimado(),pi.error(),t,LCG.huella(m.estados()));
        }
        System.out.println("CSV guardados en "+RESULTADOS.toAbsolutePath());
    }

    public static void rendimiento(long semilla) throws IOException{
        // Tres repeticiones; calentamiento fuera de la medición.
        LCG.generar(semilla,10000);
        try(BufferedWriter w=archivo("rendimiento_s"+semilla+".csv","semilla,N,pi,error_pi,chi2,D,p_chi,p_ks_aprox,tiempo_s,tiempo_ms,sha256")){
            for(int n:TAMANOS){
                double[] tiempos=new double[3];
                LCG.Muestra m=null;
                for(int r=0;r<3;r++){
                    long inicio=System.nanoTime();
                    m=LCG.generar(semilla,n);
                    tiempos[r]=(System.nanoTime()-inicio)/1e9;
                }
                Arrays.sort(tiempos); double t=tiempos[1];
                var chi=Pruebas.chiCuadrado(m.valores());
                var ks=Pruebas.kolmogorovSmirnov(m.valores());
                var pi=LCG.estimarPi(m.valores());
                fila(w,semilla,n,pi.estimado(),pi.error(),chi.estadistico(),ks.d(),chi.p(),ks.pAprox(),t,t*1000,LCG.huella(m.estados()));
                System.out.printf(Locale.ROOT,"N=%8d | pi=%.8f | error=%.8f | %.3f ms%n",n,pi.estimado(),pi.error(),t*1000);
            }
        }
    }
}
