"""Inventario en memoria: stock por código de producto."""


class Inventario:
    def __init__(self, stock_inicial=None):
        self._stock = dict(stock_inicial or {})

    def stock_de(self, codigo):
        return self._stock.get(codigo, 0)

    def hay_stock(self, codigo, cantidad):
        """Indica si hay stock suficiente para vender 'cantidad' unidades."""
        return cantidad <= self._stock.get(codigo, 0)

    def descontar(self, codigo, cantidad):
        if not self.hay_stock(codigo, cantidad):
            raise ValueError(f"stock insuficiente para {codigo}")
        self._stock[codigo] -= cantidad

    def reponer(self, codigo, cantidad):
        self._stock[codigo] = self._stock.get(codigo, 0) + cantidad
