# Clase derivada Estudiante que HEREDA de Persona

from modelos.persona import Persona

class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)  # Llama al constructor de la clase base
        self.carrera = carrera

    # POLIMORFISMO: sobrescribe el método descripcion()
    def descripcion(self):
        return f"Estudiante: {self.get_nombre()}, Edad: {self.get_edad()}, Carrera: {self.carrera}"
