from selenium.webdriver.common.by import By


class SearchCustomerPage:
    text_email_xpath = "//input[@id='SearchEmail']"
    text_firstname_xpath = "//input[@id='SearchFirstName']"
    text_lastname_xpath = "//input[@id='SearchLastName']"
    btn_search_xpath = "//button[@id='search-customers']"

    tbl_searchresult_xpath = "//table[@id='grid']"
    table_xpath = "//table[@id='customers-grid']"
    tbl_rows_xpath = "//table[@id='customers-grid']//tbody/tr"
    tbl_columns_xpath = "//table[@id='customers-grid']//tbody/tr/td"

    def __init__(self, driver):
        self.driver = driver

    def setEmail(self, email):
        self.driver.find_element(By.XPATH, self.text_email_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_email_xpath).send_keys(email)
    def setFirstName(self,firstname):
        self.driver.find_element(By.XPATH,self.text_firstname_xpath).clear()
        self.driver.find_element(By.XPATH,self.text_firstname_xpath).send_keys(firstname)

    def setLastName(self,lastname):
        self.driver.find_element(By.XPATH,self.text_lastname_xpath).clear()
        self.driver.find_element(By.XPATH,self.text_lastname_xpath).send_keys(lastname)

    def clickSearch(self):
        self.driver.find_element(By.XPATH, self.btn_search_xpath).click()

    def getNoOfRows(self):
        return len(self.driver.find_elements(By.XPATH, self.tbl_rows_xpath))
    
    def getNoOfColumns(self):
        return len(self.driver.find_elements(By.XPATH, self.tbl_columns_xpath))
    
    def searchCustomerByEmail(self,email):
        flag = False
        for r in range(1,self.getNoOfRows()+1):
            table = self.driver.find_element(By.XPATH, self.table_xpath)
            emailid = table.find_element(By.XPATH, "//table[@id='customers-grid']/tbody/tr["+str(r)+"]/td[2]").text
            if emailid == email:
                flag = True
                break
        return flag
    
    def searchCustomerByName(self,name):
        flag = False
        for r in range(1,self.getNoOfRows()+1):
            table = self.driver.find_element(By.XPATH, self.table_xpath)
            name1 = table.find_element(By.XPATH, "//table[@id='customers-grid']/tbody/tr["+str(r)+"]/td[3]").text
            if name1 == name:
                flag = True
                break
        return flag