import pytest
from pages.request_page import RequestPage


@pytest.mark.regression
@pytest.mark.parametrize(
    "loan, down_payment",
    [
        ("1000", "999999"),
        ("999999999", "10"),
    ],
    ids=["entrada_maior_que_saldo", "valor_muito_alto"],
)
def test_request_loan_denied(driver, registered_user, loan, down_payment):
    request = RequestPage(driver)

    request.request_loan(loan, down_payment)

    assert " internal error has occurred" in request.get_loan_error_message().lower()