import pytest
from src.calculos import subtotal, aplicar_cupon, costo_envio, total_pedido

# 1. Pruebas parametrizadas para subtotal
@pytest.mark.unit
@pytest.mark.parametrize("items, esperado", [
    ([("Teclado", 25.0, 2)], 50.0),
    ([("Mouse", 10.0, 3), ("Monitor", 200.0, 1)], 230.0),
    ([("Producto Gratis", 0.0, 5)], 0.0),
])
def test_subtotal_calculo_correcto(items, esperado):
    assert subtotal(items) == esperado

# 2. CASO DE FRONTERA: Envío gratis a partir de $50 (inclusive)
@pytest.mark.unit
def test_costo_envio_limite_frontera():
    assert costo_envio(50.0) == 0      # Exactamente en el límite (Envío gratis)
    assert costo_envio(49.99) == 5     # Justo por debajo (Cobra $5)

# 3. CASO DE ERROR ESPERADO: Cantidad o precio negativo en subtotal
@pytest.mark.unit
def test_subtotal_precio_o_cantidad_negativa_lanza_excepcion():
    with pytest.raises(ValueError, match="precio o cantidad negativos"):
        subtotal([("Teclado", -25.0, 1)])

# 4. Prueba para aplicación de cupón
@pytest.mark.unit
def test_aplicar_cupon_descuento_valido():
    assert aplicar_cupon(100.0, 10) == 90.0