import pytest
from pages.bill_page import BillPage

@pytest.mark.regression
@pytest.mark.parametrize(
    "blank_field, expected_text",
    [
        ("payeeName", "Payee name is required."),
        ("address", "Address is required."),
        ("city", "City is required."),
        ("state", "State is required."),
        ("zipCode", "Zip Code is required."),
        ("phone", "Phone number is required."),
        ("account", "Account number is required."),
        ("verifyAccount", "Account number is required."),
        ("amount", "The amount cannot be empty."),
    ],
    ids=["payeename", "address", "city", "state", "zipcode", "phone", "account", "verifyaccount", "amount"],
)

def test_bill_payment_required_field_blank(driver, registered_user, blank_field, expected_text):
    page = BillPage(driver)

    page.bill_payment(**{blank_field: ""})

    assert page.is_error_displayed(expected_text)


@pytest.mark.regression
def test_bill_payment_accounts_do_not_match(driver, registered_user):
    page = BillPage(driver)

    page.bill_payment(account="12345", verifyAccount="54321")

    assert page.is_error_displayed("The account numbers do not match.")