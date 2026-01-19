# Esta clase maneja la lógica del sistema (lista de personas)

class GestorPersonas:
    def __init__(self):
        self.personas = []

    def agregar_persona(self, persona):
        self.personas.append(persona)

    def mostrar_personas(self):
        for p in self.personas:
            # Aquí se usa POLIMORFISMO: cada objeto responde a descripcion() a su manera
            print(p.descripcion())
