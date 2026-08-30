"""Notificador de pedidos.

En producción enviaría un correo real; aquí simula la latencia del servicio
externo. En las pruebas de integración DEBE sustituirse con un mock.
"""
import time


class Notificador:
    def enviar(self, correo, mensaje):
        time.sleep(1.5)  # simula la latencia del servicio externo real
        print(f"[notificación] para {correo}: {mensaje}")
        return True
