import pytest
from pages.register_page import RegisterPage


@pytest.mark.regression
@pytest.mark.parametrize(
    "blank_field, error_id",
    [
        ("firstname", "customer.firstName.errors"),
        ("lastname", "customer.lastName.errors"),
        ("address", "customer.address.street.errors"),
        ("city", "customer.address.city.errors"),
        ("state", "customer.address.state.errors"),
        ("zipcode", "customer.address.zipCode.errors"),
        ("ssn", "customer.ssn.errors"),
        ("username", "customer.username.errors"),
    ],
    ids=["firstname", "lastname", "address", "city", "state", "zipcode", "ssn", "username"],
)
def test_register_required_field_blank(driver, user_data, blank_field, error_id):
    page = RegisterPage(driver)
    page.open()

    data = {
        "username": user_data["username"],
        "password": user_data["password"],
        "confirm": user_data["password"],
    }
    data[blank_field] = ""

    page.register(**data)

    assert "is required" in page.register_get_error_message(error_id).lower()


@pytest.mark.regression
def test_register_passwords_do_not_match(driver, user_data):
    page = RegisterPage(driver)
    page.open()

    page.register(
        username=user_data["username"],
        password="Senha@123",
        confirm="Outra@456",
    )

    assert "did not match" in page.register_get_error_message("repeatedPassword.errors").lower()