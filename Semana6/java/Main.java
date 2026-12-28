import controlador.Controlador;
import modelo.LCG;
import vista.Consola;
import java.util.Scanner;
import java.util.NoSuchElementException;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) throws IOException {
        long semilla=12345; int n=10000; boolean ejecutar=false,rendimiento=false;
        try{
            if(!Files.isRegularFile(Path.of("java","Main.java")))
                throw new IllegalArgumentException("Ejecute desde la raíz Semana6.");
            for(int i=0;i<args.length;i++){
                switch(args[i]){
                    case "--semilla" -> semilla=Long.parseLong(args[++i]);
                    case "--n" -> n=Integer.parseInt(args[++i]);
                    case "--ejecutar" -> ejecutar=true;
                    case "--rendimiento" -> rendimiento=true;
                    default -> throw new IllegalArgumentException("Opción desconocida: "+args[i]);
                }
            }
            if(semilla<0||semilla>=LCG.M||n<LCG.N_MIN||n>LCG.N_MAX||ejecutar&&rendimiento)
                throw new IllegalArgumentException("Semilla 0..2^32-1, N 50..1000000; seleccione una acción.");
            if(ejecutar){Controlador.ejecutar(semilla,n);return;}
            if(rendimiento){Controlador.rendimiento(semilla);return;}
            try(Scanner sc=new Scanner(System.in)){
                while(true){
                    System.out.printf("%nAPE06 | Semilla=%d | N=%d%n1. Generar, validar y exportar%n2. Cambiar semilla%n3. Cambiar N%n4. Rendimiento%n5. Salir%n",semilla,n);
                    switch((int)Consola.leer(sc,"Opción: ",1,5)){
                        case 1 -> Controlador.ejecutar(semilla,n);
                        case 2 -> semilla=Consola.leer(sc,"Semilla: ",0,LCG.M-1);
                        case 3 -> n=(int)Consola.leer(sc,"N: ",LCG.N_MIN,LCG.N_MAX);
                        case 4 -> Controlador.rendimiento(semilla);
                        case 5 -> {return;}
                    }
                }
            }
        } catch(NoSuchElementException e){System.out.println("\nPrograma finalizado.");}
          catch(IllegalArgumentException | ArrayIndexOutOfBoundsException e){
            System.err.println("Error: "+e.getMessage());System.exit(2);
        }
    }
}
