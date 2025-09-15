from selenium import webdriver
import pytest


@pytest.fixture()
def setup(browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
        return driver
    elif browser == "firefox":
        driver = webdriver.Firefox()
        return driver
    elif browser == "edge":
        driver = webdriver.Edge()
        return driver
    elif browser == "safari":
        driver = webdriver.Safari()
        return driver
    else:
        driver = webdriver.Chrome()
        return driver
    
def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--os")
@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")



########################pytest HTML Report######################

# It is hook for Adding Environment info to HTML Report
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata['Project Name'] = 'nopCommerce'
        config._metadata['Module Name'] = 'Customers'
        config._metadata['Tester Name'] = 'Anuj'


#it is hook for delete/Modify Environment info to HTML Report

@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME",None)
    metadata.pop("Plugins",None)