import pytest
from src.inventario import Inventario

@pytest.mark.unit
def test_comprar_todo_el_stock_disponible():
    """
    Intenta comprar EXACTAMENTE 10 unidades habiendo 10 en stock.
    Debería retornar True, pero debido al bug '<' retornará False y fallará.
    """
    inv = Inventario({"TEC-01": 10})
    assert inv.hay_stock("TEC-01", 10) is True