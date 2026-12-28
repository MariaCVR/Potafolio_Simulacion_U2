package modelo;

import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.HexFormat;

public final class LCG {
    public static final long A=1664525L, C=1013904223L, M=1L<<32;
    public static final int N_MIN=50, N_MAX=1_000_000;
    public record Muestra(long[] estados, double[] valores) {}
    public record Pi(double estimado, double error) {}

    public static Muestra generar(long semilla, int n) {
        if (semilla<0 || semilla>=M || n<N_MIN || n>N_MAX)
            throw new IllegalArgumentException("Semilla 0..2^32-1; N 50..1000000");
        long[] estados=new long[n];
        double[] u=new double[n];
        long x=semilla;
        for(int i=0;i<n;i++){
            x=(A*x+C)%M; // el producto máximo es menor que Long.MAX_VALUE
            estados[i]=x;
            u[i]=(double)x/M;
        }
        return new Muestra(estados,u);
    }

    public static String huella(long[] estados) {
        try {
            MessageDigest md=MessageDigest.getInstance("SHA-256");
            byte[] bytes=new byte[8];
            for(long x:estados){
                for(int j=7;j>=0;j--) { bytes[j]=(byte)x; x>>>=8; }
                md.update(bytes);
            }
            return HexFormat.of().formatHex(md.digest());
        } catch(NoSuchAlgorithmException e){ throw new IllegalStateException(e); }
    }

    public static Pi estimarPi(double[] u) {
        int pares=u.length/2, dentro=0;
        for(int i=0;i<2*pares;i+=2)
            if(u[i]*u[i]+u[i+1]*u[i+1]<=1) dentro++;
        double pi=4.0*dentro/pares;
        return new Pi(pi,Math.abs(pi-Math.PI));
    }
}
