from  typing import Dict, List, Optional
from entidades import Producto, Mesa

class GestorInventario:
    def __init__(self):
        """Administra el catalogo y el control de existencias, 
        se encarga de guardar, buscar y listar los productos"""
        self.productos: Dict[int, Producto] = {}

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un producto al inventario si no existe, en caso de existir, imprime el producto ya existe"""
        if producto.id_producto in self.productos:
            raise ValueError(f"El producto con ID {producto.id_producto} ya existe.")
        self.productos[producto.id_producto] = producto

    def buscar_producto(self, id_producto: int) -> Producto:
        """Busca un producto por su ID, si no lo encuentra, imprime el producto no existe"""
        if id_producto not in self.productos:
            raise ValueError(f"El producto con ID {id_producto} no existe.")
        return self.productos[id_producto]

    def listar_productos(self) -> List[Producto]:
        """Devuelve una lista de todos los productos en el inventario"""
        return list(self.productos.values())

    def reponer_stock(self, id_producto: int, cantidad: float) -> None:
        """Reponer stock de un producto específico"""
        producto = self.buscar_producto(id_producto)
        producto.reponer_stock(cantidad)

    def cargar_datos_iniciales(self) -> None:
        """Carga algunos productos iniciales en el inventario"""
        self.agregar_producto(Producto(1, "Spitfire", 0.03, "Cerveza_Artesanal", 50000.0)) #50 litros
        self.agregar_producto(Producto(2, "B-17 Heavy Stout", 0.035, "Cerveza_Artesanal", 30000.0)) #30 litros
        self.agregar_producto(Producto(3, "P-51 Mustang", 0.04, "Cerveza_Artesanal", 20000.0)) #20 litros
        self.agregar_producto(Producto(4, "Alitas del Comando (8 piezas)", 18.0, "Comida", 20.0))#20 unidades
        self.agregar_producto(Producto(5, "Hamburguesa Taskita", 22.0, "Comida", 15.0)) #15 unidades

"""Aquí finaliza la parte del programa donde hemos creado la clase gestor de inventario, que nos permite administrar el catalogo y el control de existencias,
además de guardar, buscar y listar los productos, así como reponer stock y cargar datos iniciales. Con esto, hemos completado la implementación de las 
clases necesarias para gestionar el inventario y las mesas en nuestro sistema."""

class GestorMesas:
    def __init__(self):
        """Administra las mesas del establecimiento, se encarga de guardar, buscar y listar las mesas"""
        self.mesas: Dict[int, Mesa] = {}

    def agregar_mesa(self, mesa: Mesa) -> None:
        """Agrega una mesa al sistema si no existe, en caso de existir, imprime la mesa ya existe"""
        if mesa.id_mesa in self.mesas:
            raise ValueError(f"La mesa con ID {mesa.id_mesa} ya existe.")
        self.mesas[mesa.id_mesa] = mesa

    def buscar_mesa(self, id_mesa: int) -> Mesa:
        """Busca una mesa por su ID, si no la encuentra, imprime la mesa no existe"""
        if id_mesa not in self.mesas:
            raise ValueError(f"La mesa con ID {id_mesa} no existe.")
        return self.mesas[id_mesa]

    def listar_mesas(self) -> List[Mesa]:
        """Devuelve una lista de todas las mesas en el sistema"""
        return list(self.mesas.values())

    def ocupar_mesa(self, id_mesa: int) -> None:
        """Marca una mesa como ocupada si no lo está, en caso de estar ocupada, imprime la mesa ya está ocupada"""
        mesa = self.buscar_mesa(id_mesa)
        mesa.ocupar()

    def obtener_mesas_libres(self) -> List[Mesa]:
        """Devuelve una lista de todas las mesas libres"""
        return [mesa for mesa in self.mesas.values() if not mesa.ocupada]

    def obtener_mesas_ocupadas(self) -> List[Mesa]:
        """Devuelve una lista de todas las mesas ocupadas"""
        return [mesa for mesa in self.mesas.values() if mesa.ocupada]

    def agregar_pedido_a_mesa(self, id_mesa: int, producto: Producto, cantidad: float) -> None:
        """Registra un producto y la cantidad consumida en la comanda de la mesa."""
        mesa = self.buscar_mesa(id_mesa)
        if not mesa.ocupada:
            raise ValueError(f"La mesa con ID {id_mesa} no está ocupada. No se puede agregar un pedido.")
        producto.descontar_stock(cantidad)  # Descontar del stock antes de agregar el pedido
        mesa.agregar_pedido(producto, cantidad)

    def liberar_mesa(self, id_mesa: int) -> float:
        """Libera la mesa si está ocupada, en caso de estar libre, imprime la mesa ya está libre"""
        mesa = self.buscar_mesa(id_mesa)
        total_a_pagar = mesa.calcular_total()
        mesa.liberar()
        return total_a_pagar

    def cargar_datos_iniciales(self) -> None:
        """Carga algunas mesas iniciales en el sistema"""
        self.agregar_mesa(Mesa(1, capacidad = 4))  # Mesa para 4 personas
        self.agregar_mesa(Mesa(2, capacidad = 2))  # Mesa para 2 personas
        self.agregar_mesa(Mesa(3, capacidad = 6))  # Mesa para 6 personas   
        self.agregar_mesa(Mesa(4, capacidad = 4))  # Mesa para 4 personas

"""Aquí finaliza la parte del programa donde hemos creado la clase gestor de mesas, que nos permite 
administrar las mesas del establecimiento,"""

"""CREADO POR: BURZUM // Correo: lizcanogonzalo2010@gmail.com"""