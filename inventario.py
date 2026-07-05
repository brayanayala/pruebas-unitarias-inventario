"""
Sistema de Gestión de Inventario - Andes Retail
-------------------------------------------------
Módulo simple que administra el stock de productos y el cálculo de
precios con descuento para una tienda. Este módulo es el sistema bajo
prueba (SUT - System Under Test) para la actividad de pruebas unitarias.

Autor: Equipo QA
"""


class InventarioError(Exception):
    """Excepción personalizada para errores de reglas de negocio del inventario."""
    pass


def calcular_precio_con_descuento(precio: float, porcentaje_descuento: float) -> float:
    """
    Calcula el precio final de un producto aplicando un porcentaje de descuento.

    Reglas de negocio:
    - El precio debe ser mayor a 0.
    - El porcentaje de descuento debe estar entre 0 y 100.

    :param precio: Precio original del producto.
    :param porcentaje_descuento: Porcentaje de descuento a aplicar (0-100).
    :return: Precio final con el descuento aplicado, redondeado a 2 decimales.
    :raises InventarioError: si el precio o el porcentaje no son válidos.
    """
    if precio <= 0:
        raise InventarioError("El precio debe ser mayor a 0.")
    if porcentaje_descuento < 0 or porcentaje_descuento > 100:
        raise InventarioError("El porcentaje de descuento debe estar entre 0 y 100.")

    precio_final = precio - (precio * porcentaje_descuento / 100)
    return round(precio_final, 2)


def validar_stock_disponible(stock_actual: int, cantidad_solicitada: int) -> bool:
    """
    Valida si hay stock suficiente para atender una solicitud de compra.

    :param stock_actual: Unidades actualmente disponibles en inventario.
    :param cantidad_solicitada: Unidades que el cliente desea comprar.
    :return: True si hay stock suficiente, False en caso contrario.
    :raises InventarioError: si algún valor es negativo.
    """
    if stock_actual < 0 or cantidad_solicitada < 0:
        raise InventarioError("Las cantidades no pueden ser negativas.")

    return cantidad_solicitada <= stock_actual


def actualizar_inventario(stock_actual: int, cantidad_vendida: int) -> int:
    """
    Descuenta del inventario la cantidad vendida y retorna el nuevo stock.

    :param stock_actual: Unidades disponibles antes de la venta.
    :param cantidad_vendida: Unidades vendidas en la transacción.
    :return: Nuevo stock resultante.
    :raises InventarioError: si la venta excede el stock disponible.
    """
    if cantidad_vendida < 0:
        raise InventarioError("La cantidad vendida no puede ser negativa.")
    if cantidad_vendida > stock_actual:
        raise InventarioError("No hay suficiente stock para completar la venta.")

    return stock_actual - cantidad_vendida
