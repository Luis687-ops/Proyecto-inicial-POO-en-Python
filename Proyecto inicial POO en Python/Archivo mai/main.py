# Archivo principal para ejecutar el programa

from modelos.persona import Persona
from modelos.estudiante import Estudiante
from servicios.gestor_personas import GestorPersonas

def main():
    gestor = GestorPersonas()

    # Crear instancias de las clases
    persona1 = Persona("Carlos", 40)
    estudiante1 = Estudiante("Ana", 20, "Ingeniería en Sistemas")
    estudiante2 = Estudiante("Luis", 22, "Medicina")

    # Agregar al gestor
    gestor.agregar_persona(persona1)
    gestor.agregar_persona(estudiante1)
    gestor.agregar_persona(estudiante2)

    # Mostrar resultados
    print("Listado de personas:\n")
    gestor.mostrar_personas()

if __name__ == "__main__":
    main()
