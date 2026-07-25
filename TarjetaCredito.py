class TarjetaCredito:
    # Atributo de clase para almacenar todas las instancias creadas (BONUS)
    todas_las_tarjetas = []

    def __init__(self, limite_credito, intereses, saldo_pagar=0):
        self.saldo_pagar = saldo_pagar
        self.limite_credito = limite_credito
        self.intereses = intereses
        # Registrar la instancia al momento de ser creada
        TarjetaCredito.todas_las_tarjetas.append(self)

    def compra(self, monto):
        if self.saldo_pagar + monto <= self.limite_credito:
            self.saldo_pagar += monto
        else:
            print("Tarjeta Rechazada, has alcanzado tu límite de crédito")
        return self  # Permite la encadenación

    def pago(self, monto):
        self.saldo_pagar -= monto
        return self  # Permite la encadenación

    def mostrar_info_tarjeta(self):
        print(f"Saldo a Pagar: ${self.saldo_pagar}")
        return self  # Permite la encadenación

    def cobrar_interes(self):
        self.saldo_pagar += self.saldo_pagar * self.intereses
        return self  # Permite la encadenación

    # Método de clase para imprimir todas las instancias (BONUS)
    @classmethod
    def imprimir_todas_las_tarjetas(cls):
        print("\n--- INFORMACIÓN DE TODAS LAS TARJETAS ---")
        for i, tarjeta in enumerate(cls.todas_las_tarjetas, 1):
            print(f"Tarjeta {i} -> Saldo: ${tarjeta.saldo_pagar} | Límite: ${tarjeta.limite_credito} | Interés: {tarjeta.intereses}")


# --- CREACIÓN DE LAS 3 TARJETAS Y PRUEBAS EN ENCADENACIÓN ---

# Tarjeta 1: Límite $1000, Interés 2% (0.02)
tarjeta1 = TarjetaCredito(1000, 0.02)
print("Ejecutando Tarjeta 1:")
tarjeta1.compra(100).compra(200).pago(50).cobrar_interes().mostrar_info_tarjeta()

# Tarjeta 2: Límite $3000, Interés 5% (0.05), Saldo inicial $100
tarjeta2 = TarjetaCredito(3000, 0.05, 100)
print("\nEjecutando Tarjeta 2:")
tarjeta2.compra(500).compra(300).compra(200).pago(150).pago(50).cobrar_interes().mostrar_info_tarjeta()

# Tarjeta 3: Límite $500, Interés 3% (0.03)
tarjeta3 = TarjetaCredito(500, 0.03)
print("\nEjecutando Tarjeta 3 (Intento de exceder límite):")
tarjeta3.compra(100).compra(100).compra(200).compra(50).compra(100).mostrar_info_tarjeta()


# --- LLAMADA AL BONUS ---
TarjetaCredito.imprimir_todas_las_tarjetas()
