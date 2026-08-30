"""Servicio de pedidos: orquesta cálculos, inventario y notificaciones."""
import itertools

from .calculos import total_pedido
from .inventario import Inventario
from .notificaciones import Notificador

_ids = itertools.count(1)

ESTADOS = ("confirmado", "pago_pendiente", "cancelado")


class Pedido:
    def __init__(self, id, correo, items, total, estado="confirmado"):
        self.id = id
        self.correo = correo
        self.items = items
        self.total = total
        self.estado = estado


class ServicioPedidos:
    def __init__(self, inventario: Inventario, notificador: Notificador):
        self._inventario = inventario
        self._notificador = notificador
        self._pedidos = {}

    def confirmar_pedido(self, correo, items, porcentaje_cupon=0):
        """Confirma un pedido: verifica stock, descuenta, calcula total y notifica."""
        for codigo, _precio, cantidad in items:
            if not self._inventario.hay_stock(codigo, cantidad):
                raise ValueError(f"stock insuficiente para {codigo}")
        for codigo, _precio, cantidad in items:
            self._inventario.descontar(codigo, cantidad)
        total = total_pedido(items, porcentaje_cupon)
        pedido = Pedido(next(_ids), correo, items, total)
        self._pedidos[pedido.id] = pedido
        self._notificador.enviar(correo, f"Pedido {pedido.id} confirmado por ${total}")
        return pedido

    def estado_de(self, id_pedido):
        pedido = self._pedidos.get(id_pedido)
        if pedido is None:
            raise KeyError(f"no existe el pedido {id_pedido}")
        return pedido.estado

    def cancelar_pedido(self, id_pedido):
        """Cancela un pedido y repone el stock. (Funcionalidad pendiente)."""
        raise NotImplementedError("cancelar_pedido aún no está implementado")
