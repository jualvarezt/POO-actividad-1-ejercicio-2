class CalculadoraSeguimiento:
    def __init__(self):
        self.suma = 0
        self.x = 0
        self.y = 0

    def ejecutar_algoritmo(self):
        self.suma = 0
        self.x = 20
        self.suma = self.suma + self.x
        self.y = 40
        self.x = self.x + (self.y ** 2)
        self.suma = self.suma + (self.x / self.y)

    def mostrar_resultado(self):
        print(f"EL VALOR DE X ES: {self.x}")
        print(f"EL VALOR DE Y ES: {self.y}")
        print(f"EL VALOR DE LA SUMA ES: {self.suma}")


seguimiento = CalculadoraSeguimiento()
seguimiento.ejecutar_algoritmo()
seguimiento.mostrar_resultado()
