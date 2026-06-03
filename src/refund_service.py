class RefundService:

    def process_refund(self, amount):

        if amount < 0:
            raise ValueError(
                "Monto inválido"
            )

        return True