import pytest
from pages.request_page import RequestPage
from selenium.webdriver.common.by import By


@pytest.mark.smoke
@pytest.mark.regression
def test_request_loan(driver, registered_user):
    request = RequestPage(driver)

    request.request_loan()

    # print("URL:", driver.current_url)
    # print("Título:", driver.title)

    # body_text = driver.find_element(By.TAG_NAME, "body").text
    # print("Conteúdo da página:\n", body_text)

    # driver.save_screenshot("screenshots/request_loan_debug.png")

    assert "Loan Request Processed" in request.get_success_loan_title()
    assert request.get_loan_status() == "Approved"
    assert "Congratulations" in request.get_success_loan_message()
    