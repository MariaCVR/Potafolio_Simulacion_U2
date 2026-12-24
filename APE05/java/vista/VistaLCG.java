
package vista;

import java.util.List;
import java.util.Locale;
import java.util.Scanner;

import modelo.ModeloLCG.Observacion;

public class VistaLCG {

    private final Scanner scanner = new Scanner(System.in);

    public String mostrarMenu() {

        System.out.println("\n======================================");
        System.out.println("    GENERADOR CONGRUENCIAL LINEAL");
        System.out.println("               JAVA");
        System.out.println("======================================");
        System.out.println("1. Generar numeros pseudoaleatorios");
        System.out.println("2. Cambiar semilla");
        System.out.println("3. Salir");
        System.out.println("======================================");

        System.out.print("Seleccione una opcion: ");

        return scanner.nextLine().trim();
    }

    public long solicitarSemilla() {

        System.out.print("Ingrese la nueva semilla: ");

        return Long.parseLong(scanner.nextLine().trim());
    }

    public void mostrarResultados(
            List<Observacion> resultados, long semilla) {

        System.out.println("\nSemilla utilizada: " + semilla);
        System.out.println(
            "Valores generados: " + resultados.size()
        );

        System.out.println("\nPrimeras 20 observaciones");
        System.out.println("---------------------------------------------");

        System.out.printf(
            "%-6s %-18s %-18s%n", "N", "X", "U"
        );

        System.out.println("---------------------------------------------");

        for (int i = 0; i < Math.min(20, resultados.size()); i++) {

            Observacion dato = resultados.get(i);

            System.out.printf(
                Locale.ROOT,
                "%-6d %-18d %.10f%n",
                dato.n, dato.x, dato.u
            );
        }
    }

    public void mostrarMensaje(String mensaje) {
        System.out.println(mensaje);
    }
}
