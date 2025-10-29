
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
import pytest

@pytest.fixture()
def setup(browser):
    if browser=='chrome':
     driver =webdriver.Chrome()
    elif browser=='firefox':
     driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()
    return driver

def  pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

#----------------HTML Reports-------------
def pytest_configure(config):
    if metadata_key in config.stash:              # only if plugin is loaded
        meta = config.stash[metadata_key]
        meta["Product Name"] = "BlueEye"
        meta["Module Name"] = "BlueEye"
        meta["Tester"] = "TestEngineer"

@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)