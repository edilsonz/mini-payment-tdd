from src.tax_service import TaxService

def test_calculate_tax():

    service = TaxService()

    assert service.calculate_tax(
        100
    ) == 18
def test_calculate_zero_tax():

    service = TaxService()

    assert service.calculate_tax(
        0
    ) == 0