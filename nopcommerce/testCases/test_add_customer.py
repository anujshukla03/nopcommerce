from pageObjects.LoginPage import LoginPage
import pytest
from utilities.readProperties import ReadConfig 
from utilities.customlogger import Loggen
from pageObjects.AddCustomerPage import AddCustomer
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
from selenium.webdriver.common.by import By



@pytest.mark.usefixtures("setup")
class Test_AddCustomer:
    baseURL = ReadConfig.getAppURL()
    username = ReadConfig.getUserEmail()    
    password = ReadConfig.getUserPassword()
    logger = Loggen.loggen()

    def test_addCustomer(self,setup):
        self.logger.info("################ Test Add Customer ################")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("################ Login is successful ################")

        self.addcust = AddCustomer(self.driver)
        self.addcust.clickCustomerMenu()
        self.addcust.clickCustomerSubMenu()
        self.addcust.clickAddNew()

        self.logger.info("################ Providing Customer Details ################")

        self.email = self.random_generator() + "@gmail.com"
        self.addcust.setEmail(self.email)
        self.addcust.setPassword("test123")        
        self.addcust.setFirstName("ABC")
        self.addcust.setCustomerRoles("Registered")
        self.addcust.selectManagerOfCustomer("Vendor 2")
        self.addcust.setGender("Male")
        self.addcust.setLastName("XYZ")
        self.addcust.setCompanyName("XYZ Company")
        self.addcust.setAdminContent("This is for testing purpose")
        self.addcust.clickSave()

        self.logger.info("################ Customer added successfully ################") 

        msg_element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.alert-success")))
        msg_text = msg_element.text

        if 'customer has been added successfully' in msg_text.lower():
            assert True
            self.logger.info("********** Add Customer Test Passed **********")
        else:
            self.driver.save_screenshot("./Screenshots/test_addCustomer.png")
            self.logger.error("********** Add Customer Test Failed **********")
            assert False
    

    @staticmethod
    def random_generator(size=8, chars=string.ascii_uppercase + string.digits):
        return ''.join(random.choice(chars) for _ in range(size))
