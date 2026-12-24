
class ModeloLCG:

    A = 1664525
    C = 1013904223
    M = 2 ** 32
    N = 10000

    def __init__(self, semilla=12345):
        if not 0 <= semilla < self.M:
            raise ValueError("Semilla fuera del rango permitido.")

        self.semilla = semilla

    def generar(self):
        resultados = []
        x = self.semilla

        for n in range(1, self.N + 1):

            x = (self.A * x + self.C) % self.M

            u = x / self.M

            resultados.append((n, x, u))

        return resultados
