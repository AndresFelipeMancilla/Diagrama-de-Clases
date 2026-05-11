class Empleado:
    def __init__(self, Nombre, Id):
        self.Nombre = Nombre
        self.Id = Id
        self.Proyectos = []
    def Agregar_Proyecto(self, Proyecto):  # Metodo para agregar proyectos
        self.Proyectos.append(Proyecto)
    def Mostrar_Proyectos(self):  # Mostrar proyectos
        print("Proyectos asignados a", self.Nombre)
        for Proyecto in self.Proyectos:
            print("-", Proyecto.Nombre)
class Proyecto:
    def __init__(self, Nombre, Descripcion, Fecha_Inicio, Fecha_Fin):
        self.Nombre = Nombre
        self.Descripcion = Descripcion
        self.Fecha_Inicio = Fecha_Inicio
        self.Fecha_Fin = Fecha_Fin
        self.Empleados = []
    def Agregar_Empleado(self, Empleado_Objeto):  # Metodo para agregar empleados
        self.Empleados.append(Empleado_Objeto)
        Empleado_Objeto.Agregar_Proyecto(self)
    def Mostrar_Empleados(self):  # Metodo para mostrar empleados
        print("Empleados asignados al Proyecto", self.Nombre)
        for Empleado_Objeto in self.Empleados:
            print("-", Empleado_Objeto.Nombre)



# Test
Empleado1 = Empleado("Carlos", 101)
Empleado2 = Empleado("Ana", 102)
Proyecto1 = Proyecto(
    "Sistema Web",
    "Desarrollo de plataforma",
    "01/05/2026",
    "30/08/2026"
)
Proyecto1.Agregar_Empleado(Empleado1)
Proyecto1.Agregar_Empleado(Empleado2)
Proyecto1.Mostrar_Empleados()
Empleado1.Mostrar_Proyectos()