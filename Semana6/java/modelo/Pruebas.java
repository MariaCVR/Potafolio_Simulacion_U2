package modelo;
import java.util.Arrays;

public final class Pruebas {
    public static final int K=10;
    public static final double ALFA=0.05;
    public record Chi(int[] observadas,double esperada,double[] aportes,double estadistico,int gl,double p){}
    public record KS(double[] ordenados,double dMas,double dMenos,double d,double pAprox){}

    public static String decision(double p){return p<ALFA?"Rechazar H0":"No rechazar H0";}
    private static void validar(double[] u){
        if(u.length<50) throw new IllegalArgumentException("N mínimo: 50");
        for(double v:u) if(!Double.isFinite(v)||v<0||v>=1)
            throw new IllegalArgumentException("Valores deben estar en [0,1).");
    }

    public static Chi chiCuadrado(double[] u){
        validar(u);
        int[] obs=new int[K];
        double e=(double)u.length/K, suma=0;
        double[] aportes=new double[K];
        for(double v:u){
            int j=0;
            while(j<K-1 && v>=(j+1)/(double)K) j++;
            obs[j]++;
        }
        for(int j=0;j<K;j++){
            double dif=obs[j]-e;
            aportes[j]=dif*dif/e;
            suma+=aportes[j];
        }
        return new Chi(obs,e,aportes,suma,K-1,pChi(suma));
    }

    /**
     * Q(9/2, chi2/2): gamma incompleta regularizada superior.
     * Serie convergente para P y fracción continua de Lentz para Q.
     * Gamma(9/2)=105*sqrt(pi)/16, sin dependencia externa.
     */
    public static double pChi(double chi2){
        if(!Double.isFinite(chi2)||chi2<0) throw new IllegalArgumentException("Chi² inválido");
        if(chi2==0) return 1;
        double a=4.5,x=chi2/2,logGamma=Math.log(105*Math.sqrt(Math.PI)/16);
        double pref=Math.exp(a*Math.log(x)-x-logGamma);
        if(x<a+1){
            double term=1/a,sum=term;
            for(int i=1;i<10000;i++){
                term*=x/(a+i); sum+=term;
                if(Math.abs(term)<Math.abs(sum)*1e-15) return limitar(1-pref*sum);
            }
        }else{
            double tiny=1e-300,b=x+1-a,c=1/tiny,d=1/b,h=d;
            for(int i=1;i<10000;i++){
                double an=-i*(i-a);
                b+=2;
                d=an*d+b; if(Math.abs(d)<tiny)d=tiny;
                c=b+an/c; if(Math.abs(c)<tiny)c=tiny;
                d=1/d; double delta=d*c; h*=delta;
                if(Math.abs(delta-1)<1e-15)return limitar(pref*h);
            }
        }
        throw new ArithmeticException("No convergió la función gamma");
    }
    private static double limitar(double p){return Math.max(0,Math.min(1,p));}

    public static KS kolmogorovSmirnov(double[] u){
        validar(u);
        double[] x=u.clone(); Arrays.sort(x);
        int n=x.length;
        double dp=0,dm=0;
        for(int i=0;i<n;i++){
            dp=Math.max(dp,(i+1)/(double)n-x[i]);
            dm=Math.max(dm,x[i]-i/(double)n);
        }
        double d=Math.max(dp,dm);
        return new KS(x,dp,dm,d,pKSAprox(n,d));
    }

    /** Cola de Kolmogorov asintótica con corrección de tamaño finito. */
    public static double pKSAprox(int n,double d){
        if(d<=0)return 1;
        double z=(Math.sqrt(n)+0.12+0.11/Math.sqrt(n))*d,suma=0;
        if(z<1.18){
            for(int j=1;j<1000;j++){
                double t=Math.exp(-Math.pow(2*j-1,2)*Math.PI*Math.PI/(8*z*z));
                suma+=t; if(t<1e-16)break;
            }
            return limitar(1-Math.sqrt(2*Math.PI)/z*suma);
        }
        for(int j=1;j<1000;j++){
            double t=Math.exp(-2.0*j*j*z*z);
            suma+=(j%2==1?t:-t); if(t<1e-16)break;
        }
        return limitar(2*suma);
    }
}
