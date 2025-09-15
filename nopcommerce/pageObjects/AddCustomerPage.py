from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time
from selenium.webdriver.support import expected_conditions as EC


class AddCustomer:
    # Locators
    # link_addcustomermenu_xpath = "//a[@href='#']/p[contains(text(), 'Customers')]"
    link_addcustomermenu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"

    link_customersubmenu_xpath = "//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
    btn_Addnew_xpath = "//a[@href='/Admin/Customer/Create']"

    text_Email_xpath = "//input[@id='Email']"
    text_Password_xpath = "//input[@id='Password']"
    text_FirstName_xpath = "//input[@id='FirstName']"
    text_LastName_xpath = "//input[@id='LastName']"
    radiobtn_gendermale_xpath = "//input[@id='Gender_Male']"
    radiobtn_genderfemale_xpath = "//input[@id='Gender_Female']"
    text_companyname_xpath = "//input[@id='Company']"
    checkbox_tax_xpath = "//input[@id='IsTaxExempt']"
    dropdown_newsletter_xpath =  "//select[@id='SelectedNewsletterSubscriptionStoreIds']/following-sibling::span//span[@class='select2-selection select2-selection--multiple']"
    dropdown_customerrole_xpath  = "//select[@id='SelectedCustomerRoleIds']/following-sibling::span//span[@class='select2-selection select2-selection--multiple']"
    dropdown_managerofcustomer_xpath = "//select[@id='VendorId']"
    checkbox_active_xpath = "//input[@id='Active']"
    checkbox_customermustchangepass_xpath = "//input[@id='MustChangePassword']"
    textarea_admincontent_xpath = "//textarea[@id='AdminComment']"

    btn_save_xpath = "//button[@name='save']"
    btn_saveandcontinue_xpath = "//button[@name='save-continue']"

    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Actions
    def clickCustomerMenu(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.link_addcustomermenu_xpath))).click()

    def clickCustomerSubMenu(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.link_customersubmenu_xpath))).click()

    def clickAddNew(self):
        self.driver.find_element(By.XPATH, self.btn_Addnew_xpath).click()

    def setEmail(self, email):
        self.driver.find_element(By.XPATH, self.text_Email_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_Email_xpath).send_keys(email)

    def setPassword(self, password):
        self.driver.find_element(By.XPATH, self.text_Password_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_Password_xpath).send_keys(password)

    def setFirstName(self, firstname):
        self.driver.find_element(By.XPATH, self.text_FirstName_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_FirstName_xpath).send_keys(firstname)

    def setLastName(self, lastname):
        self.driver.find_element(By.XPATH, self.text_LastName_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_LastName_xpath).send_keys(lastname)

    def setGender(self, gender):
        if gender == "Male":
            male_radio = self.driver.find_element(By.XPATH, self.radiobtn_gendermale_xpath)
            self.driver.execute_script("arguments[0].click();", male_radio)
        elif gender == "Female":
            female_radio = self.driver.find_element(By.XPATH, self.radiobtn_genderfemale_xpath)
            self.driver.execute_script("arguments[0].click();", female_radio)

    def setCompanyName(self, companyname):
        self.driver.find_element(By.XPATH, self.text_companyname_xpath).clear()
        self.driver.find_element(By.XPATH, self.text_companyname_xpath).send_keys(companyname)

    def clickTaxExempt(self):
        self.driver.find_element(By.XPATH, self.checkbox_tax_xpath).click()

    def setNewsletter(self, newsletter):
        self.driver.find_element(By.XPATH, self.dropdown_newsletter_xpath).click()
        time.sleep(1)
        item = self.driver.find_element(By.XPATH, f"//ul[@id='select2-SelectedNewsletterSubscriptionStoreIds-results']/li[contains(text(),'{newsletter}')]")
        self.driver.execute_script("arguments[0].click();", item)

    def setCustomerRoles(self, customerrole):
        self.driver.find_element(By.XPATH, self.dropdown_customerrole_xpath).click()
        time.sleep(1)

        # Build dynamic xpath for role
        role_xpath = f"//ul[@id='select2-SelectedCustomerRoleIds-results']/li[contains(text(),'{customerrole}')]"
        role_item = self.driver.find_element(By.XPATH, role_xpath)

        # Select role with JS (more reliable)
        self.driver.execute_script("arguments[0].click();", role_item)
        time.sleep(1)

        # ✅ Click outside to close dropdown
        self.driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(1)

    def selectManagerOfCustomer(self, managerofcustomer):
        self.driver.find_element(By.XPATH, self.dropdown_managerofcustomer_xpath).send_keys(managerofcustomer)

    def setAdminContent(self, admincontent):
        self.driver.find_element(By.XPATH, self.textarea_admincontent_xpath).clear()
        self.driver.find_element(By.XPATH, self.textarea_admincontent_xpath).send_keys(admincontent)

    def checkCustomerMustChangePass(self):
        self.driver.find_element(By.XPATH, self.checkbox_customermustchangepass_xpath).click()

    def clickSaveAndContinue(self):
        self.driver.find_element(By.XPATH, self.btn_saveandcontinue_xpath).click()

    def clickSave(self):
        self.driver.find_element(By.XPATH, self.btn_save_xpath).click()
