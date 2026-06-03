from src.refund_service import RefundService
import pytest

def test_refund_approved():

    service = RefundService()

    assert service.process_refund(
        100
    ) is True


def test_refund_negative_amount():

    service = RefundService()

    with pytest.raises(ValueError):
        service.process_refund(
            -100
        )