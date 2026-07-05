"""
Pruebas Unitarias - Sistema de Gestión de Inventario
------------------------------------------------------
Caso de prueba 1: calculo correcto de precio con descuento (camino feliz)
Caso de prueba 2: validacion de stock disponible - caso limite (frontera)
Caso de prueba 3: actualizacion de inventario con venta invalida (manejo de error)
"""

import pytest
from inventario import (
    calcular_precio_con_descuento,
    validar_stock_disponible,
    actualizar_inventario,
    InventarioError,
)


def test_caso_01_calcular_precio_con_descuento():
    """
    CP-01: Verifica que el sistema calcule correctamente el precio final
    de un producto de $100.000 con un descuento del 20%.
    Resultado esperado: 80000.0
    """
    resultado = calcular_precio_con_descuento(100000, 20)
    assert resultado == 80000.0


def test_caso_02_validar_stock_disponible_caso_limite():
    """
    CP-02: Verifica el comportamiento en el valor frontera, cuando la
    cantidad solicitada es EXACTAMENTE igual al stock disponible.
    Resultado esperado: True (se permite la venta)
    """
    resultado = validar_stock_disponible(stock_actual=5, cantidad_solicitada=5)
    assert resultado is True


def test_caso_03_actualizar_inventario_venta_excede_stock():
    """
    CP-03: Verifica que el sistema rechace una venta cuando la cantidad
    vendida es mayor al stock disponible, lanzando la excepcion de negocio.
    Resultado esperado: se lanza InventarioError
    """
    with pytest.raises(InventarioError):
        actualizar_inventario(stock_actual=3, cantidad_vendida=10)
