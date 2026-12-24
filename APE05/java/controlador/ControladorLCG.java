
package controlador;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

import modelo.ModeloLCG;
import modelo.ModeloLCG.Observacion;
import vista.VistaLCG;

public class ControladorLCG {

    private ModeloLCG modelo;
    private final VistaLCG vista;

    public ControladorLCG() {

        modelo = new ModeloLCG(12345);
        vista = new VistaLCG();
    }

    private void guardarResultados(
            List<Observacion> resultados) throws IOException {

        Path carpeta = Paths.get(
            "resultados",
            "semilla_" + modelo.getSemilla()
        );

        Files.createDirectories(carpeta);

        Path ruta = carpeta.resolve("resultados_java.csv");

        try (BufferedWriter archivo = Files.newBufferedWriter(ruta)) {

            archivo.write("n,X,U");
            archivo.newLine();

            for (Observacion dato : resultados) {

                archivo.write(
                    dato.n + "," + dato.x + "," + dato.u
                );

                archivo.newLine();
            }
        }

        vista.mostrarMensaje(
            "\nResultados guardados en: "
            + ruta.toAbsolutePath()
        );
    }

    public void iniciar() {

        while (true) {

            String opcion = vista.mostrarMenu();

            switch (opcion) {

                case "1":

                    List<Observacion> resultados = modelo.generar();

                    vista.mostrarResultados(
                        resultados,
                        modelo.getSemilla()
                    );

                    try {

                        guardarResultados(resultados);

                    } catch (IOException e) {

                        vista.mostrarMensaje(
                            "Error al guardar: " + e.getMessage()
                        );
                    }

                    break;

                case "2":

                    try {

                        long semilla = vista.solicitarSemilla();

                        modelo = new ModeloLCG(semilla);

                        vista.mostrarMensaje(
                            "Semilla actualizada: " + semilla
                        );

                    } catch (IllegalArgumentException e) {

                        vista.mostrarMensaje(
                            "Ingrese una semilla entera entre "
                            + "0 y 4294967295."
                        );
                    }

                    break;

                case "3":

                    vista.mostrarMensaje("Programa finalizado.");

                    return;

                default:

                    vista.mostrarMensaje("Opcion no valida.");
            }
        }
    }
}
