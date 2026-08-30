"""Aplicación web "Gestión de pedidos" — Pruebas y Depuración de Software (FS105).

Ejecutar:  python app.py   →  http://localhost:8000
"""
from flask import Flask, render_template, request

from src.inventario import Inventario
from src.notificaciones import Notificador
from src.pedidos import ServicioPedidos
from src.calculos import subtotal

app = Flask(__name__)

CATALOGO = {
    "TEC-01": ("Teclado mecánico", 25.0),
    "MOU-02": ("Mouse inalámbrico", 10.0),
    "MON-03": ("Monitor 24''", 200.0),
}
inventario = Inventario({"TEC-01": 10, "MOU-02": 5, "MON-03": 2})
servicio = ServicioPedidos(inventario, Notificador())


@app.route("/", methods=["GET", "POST"])
def crear_pedido():
    mensaje, error = None, None
    if request.method == "POST":
        codigo = request.form.get("producto", "")
        try:
            cantidad = int(request.form.get("cantidad", "0"))
            correo = request.form.get("correo", "").strip()
            cupon = int(request.form.get("cupon") or 0)
            if not correo:
                raise ValueError("el correo es obligatorio")
            nombre, precio = CATALOGO[codigo]
            pedido = servicio.confirmar_pedido(correo, [(codigo, precio, cantidad)], cupon)
            mensaje = f"Pedido {pedido.id} creado. Total: ${pedido.total}"
        except (ValueError, KeyError) as e:
            error = str(e)
    return render_template("index.html", catalogo=CATALOGO,
                           inventario=inventario, mensaje=mensaje, error=error)


@app.route("/estado", methods=["GET"])
def estado():
    resultado, error = None, None
    id_pedido = request.args.get("id")
    if id_pedido:
        try:
            resultado = servicio.estado_de(int(id_pedido))
        except (KeyError, ValueError) as e:
            error = str(e)
    return render_template("estado.html", id_pedido=id_pedido,
                           resultado=resultado, error=error)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
