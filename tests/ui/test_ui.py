import pytest
from playwright.sync_api import Page, expect

@pytest.mark.ui
def test_crear_pedido_exitoso_ui(page: Page):
    # 1. Navegar a la aplicación local
    page.goto("http://localhost:8000")

    # 2. Llenar el formulario usando localizadores accesibles
    page.get_by_role("combobox").select_option("TEC-01")
    page.get_by_label("Cantidad").fill("2")
    page.get_by_label("Correo").fill("usuario@test.com")
    
    # 3. Hacer clic en el botón de envío
    page.get_by_role("button", name="Crear pedido").click()

    # 4. Aserción Web-First usando el rol "status" del mensaje de confirmación
    mensaje_confirmacion = page.get_by_role("status")
    expect(mensaje_confirmacion).to_be_visible()
    expect(mensaje_confirmacion).to_contain_text("creado. Total: $")