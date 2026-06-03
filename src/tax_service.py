class TaxService:

    TAX_RATE = 0.18

    def calculate_tax(self, amount):

        if amount == 0:
            return 0

        return amount * self.TAX_RATE