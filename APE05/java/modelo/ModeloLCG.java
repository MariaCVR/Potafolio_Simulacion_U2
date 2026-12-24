
package modelo;

import java.util.ArrayList;
import java.util.List;

public class ModeloLCG {

    public static final long A = 1664525L;
    public static final long C = 1013904223L;
    public static final long M = 1L << 32;
    public static final int N = 10000;

    private final long semilla;

    public ModeloLCG(long semilla) {

        if (semilla < 0 || semilla >= M) {
            throw new IllegalArgumentException(
                "Semilla fuera del rango permitido."
            );
        }

        this.semilla = semilla;
    }

    public long getSemilla() {
        return semilla;
    }

    public static class Observacion {

        public final int n;
        public final long x;
        public final double u;

        public Observacion(int n, long x, double u) {
            this.n = n;
            this.x = x;
            this.u = u;
        }
    }

    public List<Observacion> generar() {

        List<Observacion> resultados = new ArrayList<>();

        long x = semilla;

        for (int n = 1; n <= N; n++) {

            x = (A * x + C) % M;

            double u = (double) x / M;

            resultados.add(new Observacion(n, x, u));
        }

        return resultados;
    }
}
