from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os

class RegisterData:
    
    URL_SITE = os.getenv("BASE_URL", "https://parabank.parasoft.com/parabank/index.htm")
    FIRSTNAME_INPUT = "lucas"
    LASTNAME_INPUT = "oliveira"
    ADDRESS_INPUT = "Rua Anonima"
    CITY_INPUT = "São Paulo"
    STATE_INPUT = "São Paulo"
    ZIP_CODE_INPUT = "359"
    PHONE_INPUT = "1197677675"
    SSN_INPUT = "11"
    
    USERNAME_INPUT = "lucasoh"
    PASSWORD_INPUT = "lucas123"
    CONFIRM_INPUT = "lucas123"

class TransferData:
    AMOUNT = "10"

class BillPaymentData:
    ACCOUNT = "14787"
    AMOUNT  = "50"

class LoanData:
    LOAN_AMMOUNT = "20"
    DOWN_PAYMENT = "5"

class UpdateData:
    UPDATE_FIRST_NAME = "Rubens"
    UPDATE_LAST_NAME = "Silva"
    UPDATE_ADDRESS = "Rua Teste"
    UPDATE_CITY = "Brasília"
    UPDATE_STATE = "Centro"
    UPDATE_ZIP_CODE = "DF"
    UPDATE_PHONE = "11945467484"