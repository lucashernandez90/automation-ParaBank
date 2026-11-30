import pytest
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("usuario_inexistente", "senha_errada", "could not be verified"),
        ("", "", "enter a username and password"),
        ("", "Senha@123", "enter a username and password"),
        ("qa_qualquer", "", "enter a username and password"),
    ],
    ids=["usuario_inexistente", "campos_vazios", "usuario_vazio", "senha_vazia"],
)
def test_login_invalid_data(driver, username, password, expected):
    login = LoginPage(driver)
    login.open()

    login.login(username, password)

    assert expected in login.get_error_message().lower()
    assert not login.is_logged_in(timeout=2)


@pytest.mark.regression
def test_login_wrong_password_for_existing_user(driver, registered_user):
    login = LoginPage(driver)

    login.logout()
    login.login(registered_user["username"], "SenhaErrada@999")

    assert "could not be verified" in login.get_error_message().lower()
    assert not login.is_logged_in(timeout=2)