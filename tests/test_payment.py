from src.payment_service import PaymentService
import pytest

def test_payment_approved():

    service = PaymentService()

    assert service.process_payment(
        500,
        "CARD"
    ) is True


def test_reject_payment_below_minimum():

    service = PaymentService()

    with pytest.raises(ValueError):
        service.process_payment(
            5,
            "CARD"
        )


def test_reject_payment_above_daily_limit():

    service = PaymentService()

    with pytest.raises(ValueError):
        service.process_payment(
            6000,
            "CARD"
        )
