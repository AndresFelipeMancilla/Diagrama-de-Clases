class Producto:
    def __init__(self, Nombre, Precio, Categoria):
        self.Nombre = Nombre
        self.Precio = Precio
        self.Categoria = Categoria
class Carrito:
    def __init__(self):
        self.Productos = []
    def Agregar_Producto(self, Nombre, Precio, Categoria):  # Metodo para agregar productos
        Nuevo_Producto = Producto(Nombre, Precio, Categoria)
        self.Productos.append(Nuevo_Producto)

        print("Producto agregado al carrito.")
    def Eliminar_Producto(self, Nombre_Producto):  # Metodo para eliminar productos
        for Producto_Objeto in self.Productos:
            if Producto_Objeto.Nombre == Nombre_Producto:
                self.Productos.remove(Producto_Objeto)
                print("Producto eliminado.")
                return
        print("Producto no encontrado.")
    def Calcular_Total(self):  # Metodo para calcular total
        Total = 0
        for Producto_Objeto in self.Productos:
            Total += Producto_Objeto.Precio
        return Total
    def Mostrar_Productos(self):  # Metodo para mostrar productos
        print("Productos en el carrito:")

        for Producto_Objeto in self.Productos:
            print(
                Producto_Objeto.Nombre,
                "-",
                Producto_Objeto.Categoria,
                "- $",
                Producto_Objeto.Precio
            )



# Testing
Carrito1 = Carrito()
Carrito1.Agregar_Producto("Laptop", 2500, "Tecnologia")
Carrito1.Agregar_Producto("Mouse", 80, "Accesorios")
Carrito1.Mostrar_Productos()
print("Total a pagar:", Carrito1.Calcular_Total())
Carrito1.Eliminar_Producto("Mouse")
print("Nuevo total:", Carrito1.Calcular_Total())