class Articulo:
    def __init__(self, Codigo, Nombre, Cantidad, Precio):
        self.Codigo = Codigo
        self.Nombre = Nombre
        self.Cantidad = Cantidad
        self.Precio = Precio
class Inventario:
    def __init__(self):
        self.Articulos = []
    def Agregar_Articulo(self, Codigo, Nombre, Cantidad, Precio):  # Metodo para agregar articulos
        Nuevo_Articulo = Articulo(
            Codigo,
            Nombre,
            Cantidad,
            Precio
        )
        self.Articulos.append(Nuevo_Articulo)
        print("Articulo agregado al inventario.")
    def Eliminar_Articulo(self, Codigo_Articulo):  # Metodo para eliminar articulos
        for Articulo_Objeto in self.Articulos:
            if Articulo_Objeto.Codigo == Codigo_Articulo:
                self.Articulos.remove(Articulo_Objeto)
                print("Articulo eliminado.")
                return
        print("Articulo no encontrado.")
    def Listar_Articulos(self):  # Metodo para listar articulos
        print("Inventario de la tienda:")
        for Articulo_Objeto in self.Articulos:
            print(
                "Codigo:",
                Articulo_Objeto.Codigo,
                "| Nombre:",
                Articulo_Objeto.Nombre,
                "| Cantidad:",
                Articulo_Objeto.Cantidad,
                "| Precio:",
                Articulo_Objeto.Precio
            )



# Ejemplo de uso
Inventario1 = Inventario()
Inventario1.Agregar_Articulo(
    "A101",
    "Laptop",
    5,
    2500
)
Inventario1.Agregar_Articulo(
    "A102",
    "Mouse",
    10,
    80
)
Inventario1.Listar_Articulos()
Inventario1.Eliminar_Articulo("A102")
Inventario1.Listar_Articulos()