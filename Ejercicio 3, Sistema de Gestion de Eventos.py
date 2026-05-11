class Persona:
    def __init__(self, Nombre, Email):
        self.Nombre = Nombre
        self.Email = Email
class Evento:
    def __init__(self, Nombre, Fecha, Ubicacion):
        self.Nombre = Nombre
        self.Fecha = Fecha
        self.Ubicacion = Ubicacion
        self.Participantes = []
    def Agregar_Participante(self, Persona_Objeto):  # Metodo para agregar participantes
        self.Participantes.append(Persona_Objeto)

        print(Persona_Objeto.Nombre, "fue agregado al evento.")
    def Mostrar_Asistentes(self):  # Metodo para mostrar asistentes
        print("Evento:", self.Nombre)
        print("Fecha:", self.Fecha)
        print("Ubicacion:", self.Ubicacion)
        print("Lista de asistentes:")
        for Persona_Objeto in self.Participantes:
            print("-", Persona_Objeto.Nombre, "-", Persona_Objeto.Email)



# Test
Persona1 = Persona("Carlos", "carlos@gmail.com")
Persona2 = Persona("Ana", "ana@gmail.com")
Evento1 = Evento(
    "Conferencia Tecnologia",
    "15/06/2026",
    "Barranquilla"
)
Evento1.Agregar_Participante(Persona1)
Evento1.Agregar_Participante(Persona2)
Evento1.Mostrar_Asistentes()