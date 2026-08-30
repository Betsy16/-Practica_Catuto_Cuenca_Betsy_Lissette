"""Funciones de negocio: subtotales, cupones y envío.

Asignatura: Pruebas y Depuración de Software (FS105) — UCACUE.
"""


def subtotal(items):
    """Calcula el subtotal de una lista de items.

    Cada item es una tupla (nombre, precio, cantidad).
    Rechaza precios o cantidades negativos.
    """
    total = 0
    for nombre, precio, cantidad in items:
        if precio < 0 or cantidad < 0:
            raise ValueError(f"precio o cantidad negativos en {nombre}")
        total += precio * cantidad
    return round(total, 2)


def aplicar_cupon(monto, porcentaje):
    """Aplica un descuento porcentual sobre el monto.

    El porcentaje debe estar entre 0 y 100 (inclusive).
    """
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("porcentaje fuera de rango")
    return round(monto - monto * porcentaje / 100, 2)


def costo_envio(monto):
    """Envío gratuito desde $50 (inclusive); bajo ese monto cuesta $5."""
    if monto >= 50:
        return 0
    return 5


def total_pedido(items, porcentaje_cupon=0):
    """Total = subtotal con cupón aplicado + costo de envío sobre el monto ya descontado."""
    sub = subtotal(items)
    con_descuento = aplicar_cupon(sub, porcentaje_cupon)
    return round(con_descuento + costo_envio(con_descuento), 2)
