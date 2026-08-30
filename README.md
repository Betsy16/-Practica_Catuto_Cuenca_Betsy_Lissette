# Gestión de pedidos — aplicación de práctica (FS105)

# Práctica Laboratorio: Suite de Pruebas y Gestión de Pedidos

Proyecto de automatización y aseguramiento de calidad (QA) para un sistema de gestión de pedidos hecho en flask(python). Incluye pruebas unitarias, de integración, interfaz de usuario (UI) con Playwright y resolución de fallas mediante pruebas de regresión.

---

## 🛠️ Requisitos Previos

- **Python:** 3.10+
- **Virtualenv:** Entorno virtual configurado e instalado.
- **Navegadores de Playwright:** Instalados correctamente.

## Instalación y ejecución

```bash
# Python
creacion de entorno virtual python -m venv venv
pip install -r requirements.txt
playwright install chromium      # solo para la fase de UI
python app.py                    # → http://localhost:8000
```

## Estructura

```
src/            lógica de negocio (Python): calculos, inventario, pedidos, notificaciones
src_js/         espejo de calculos en JavaScript (para Jest)
templates/      páginas web (crear pedido y consultar estado)
tests/unit          ← tus pruebas unitarias (pytest -m unit  |  npm test)
tests/integration   ← tus pruebas de integración (pytest -m integration)
tests/ui            ← tus pruebas Playwright (pytest -m ui, con la app corriendo)
```

## Comandos de pruebas

```bash
pytest tests/unit/ -v
pytest tests/integration/ -v
pytest tests/ui/ --headed          # requiere python app.py corriendo en otra terminal
```


