import pytest
from unittest.mock import MagicMock
from src.inventario import Inventario
from src.pedidos import ServicioPedidos

# Fixture con limpieza (yield) para asegurar independencia entre pruebas
@pytest.fixture
def inventario_limpio():
    inv = Inventario({"TEC-01": 10})
    yield inv
    inv.reponer("TEC-01", 10)  # Limpieza post-ejecución

# 1. Prueba de integración con Fixture (descuento de stock)
@pytest.mark.integration
def test_confirmar_pedido_descuenta_inventario(inventario_limpio):
    notificador_mock = MagicMock()
    servicio = ServicioPedidos(inventario_limpio, notificador_mock)
    
    # IMPORTANTE: Se solicita 5 (menor al stock de 10) para evitar el bug antes de corregirlo
    pedido = servicio.confirmar_pedido("cliente@correo.com", [("TEC-01", 25.0, 5)], porcentaje_cupon=0)
    
    assert pedido.estado == "confirmado"
    assert inventario_limpio.stock_de("TEC-01") == 5

# 2. Prueba de integración sustituyendo Notificador por un Mock
@pytest.mark.integration
def test_confirmar_pedido_notifica_al_cliente_con_mock(inventario_limpio):
    mock_notificador = MagicMock()
    servicio = ServicioPedidos(inventario_limpio, mock_notificador)
    
    pedido = servicio.confirmar_pedido("cliente@correo.com", [("TEC-01", 25.0, 2)], porcentaje_cupon=0)
    
    # Verificar que el mock se ejecutó exactamente 1 vez con el mensaje correcto
    mock_notificador.enviar.assert_called_once_with(
        "cliente@correo.com",
        f"Pedido {pedido.id} confirmado por ${pedido.total}"
    )