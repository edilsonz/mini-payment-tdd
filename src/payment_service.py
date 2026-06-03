class PaymentService:

    MIN_AMOUNT = 10
    DAILY_LIMIT = 5000

    def process_payment(self, amount, method):

        if amount < self.MIN_AMOUNT:
            raise ValueError(
                "Monto mínimo no permitido"
            )

        if amount > self.DAILY_LIMIT:
            raise ValueError(
                "Límite diario excedido"
            )

        return True