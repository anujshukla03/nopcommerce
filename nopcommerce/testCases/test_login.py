from pageObjects.LoginPage import LoginPage
import pytest
from utilities.readProperties import ReadConfig 
from utilities.customlogger import Loggen

@pytest.mark.usefixtures("setup")
class Test_001_Login:
    baseURL = ReadConfig.getAppURL()
    username = ReadConfig.getUserEmail()    
    password = ReadConfig.getUserPassword()
    logger = Loggen.loggen()

    def test_loginPageTitle(self,setup):
        self.logger.info("********** Test_001_Login **********")
        self.logger.info("********** Verifying Login Page Title **********")

        self.driver = setup
        self.driver.get(self.baseURL)
        act_title = self.driver.title
        if act_title == "nopCommerce demo store. Login":
            assert True
            self.logger.info("********** Login Page Title Test Passed **********")
            self.driver.close()
        else:
            self.driver.save_screenshot("./Screenshots/test_loginPageTitle.png")
            self.driver.close()
            self.logger.error("********** Login Page Title Test Failed **********")
            assert False


    @pytest.mark.usefixtures("setup")
    def test_login(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.login = LoginPage(self.driver)
        self.login.setUserName(self.username)
        self.login.setPassword(self.password)   
        self.login.clickLogin()
        act_title = self.driver.title
        if act_title == "Dashboard / nopCommerce administration":
            assert True
            self.logger.info("********** Login Test Passed **********")
            self.driver.close()
        else:
            self.driver.save_screenshot("./Screenshots/test_login.png")
            self.driver.close()
            self.logger.error("********** Login Test Failed **********")
            assert False
    