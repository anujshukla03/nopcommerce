from utilities.readProperties import ReadConfig 
from utilities.customlogger import Loggen
import pytest
from pageObjects.SearchCustomerPage import SearchCustomerPage
from pageObjects.LoginPage import LoginPage
import time
from pageObjects.AddCustomerPage import AddCustomer

@pytest.mark.usefixtures("setup")
class Test_SearchCustomer:
    baseURL = ReadConfig.getAppURL()
    username = ReadConfig.getUserEmail()    
    password = ReadConfig.getUserPassword()
    logger = Loggen.loggen()
    def test_searchCustomer(self,setup):
        self.logger.info("********** Test_003_SearchCustomer **********")
        self.logger.info("********** Verifying Search Customer **********")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.login = LoginPage(self.driver)
        self.login.setUserName(self.username)
        self.login.setPassword(self.password)
        self.login.clickLogin()
        self.logger.info("********** Login Successful **********")
        self.logger.info("********** Starting Search Customer Test **********")
        

        self.addcust = AddCustomer(self.driver)
        self.searchcust = SearchCustomerPage(self.driver)
        self.addcust.clickCustomerMenu()
        self.addcust.clickCustomerSubMenu()
        self.searchcust.setFirstName("Victoria")
        self.searchcust.setLastName("Terces")
        self.searchcust.clickSearch()
        time.sleep(5)
        status = self.searchcust.searchCustomerByName("Victoria Terces")
        assert True == status
        self.logger.info("********** Search Customer Test Passed **********")
        self.driver.close()