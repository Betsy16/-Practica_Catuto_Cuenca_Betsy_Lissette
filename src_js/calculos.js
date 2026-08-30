/** Funciones de negocio (espejo de src/calculos.py) para la fase unitaria en Jest. */

function subtotal(items) {
  let total = 0;
  for (const [nombre, precio, cantidad] of items) {
    if (precio < 0 || cantidad < 0) {
      throw new Error(`precio o cantidad negativos en ${nombre}`);
    }
    total += precio * cantidad;
  }
  return Math.round(total * 100) / 100;
}

function aplicarCupon(monto, porcentaje) {
  if (porcentaje < 0 || porcentaje > 100) {
    throw new Error("porcentaje fuera de rango");
  }
  return Math.round((monto - (monto * porcentaje) / 100) * 100) / 100;
}

function costoEnvio(monto) {
  return monto >= 50 ? 0 : 5;
}

function totalPedido(items, porcentajeCupon = 0) {
  const conDescuento = aplicarCupon(subtotal(items), porcentajeCupon);
  return Math.round((conDescuento + costoEnvio(conDescuento)) * 100) / 100;
}

module.exports = { subtotal, aplicarCupon, costoEnvio, totalPedido };
