from datetime import datetime
from pathlib import Path

import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

from pageObjects.LoginPage import LoginPage

class Test_Login:
 baseUrl = ReadConfig.getApplicationURl()
 username= ReadConfig.getUsername()
 password = ReadConfig.getPassword()
 expected_title = "BlueEye"
 logger=LogGen.loggen()
 def test_home_page_title(self,setup):
        self.driver = setup
        self.driver.get(self.baseUrl)
        actual_title = self.driver.title
        self.driver.close()

        if actual_title == "BlueEye":
            assert True
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_homepage.png")
            assert False

 @pytest.mark.sanity
 def test_login(self,setup):
       self.logger.info("**********Verify login test  **********")
       self.driver = setup
       self.driver.get(self.baseUrl)
       self.lp = LoginPage(self.driver)
       self.lp.set_username(self.username)
       self.lp.set_password(self.password)
       self.lp.login()
       actual_title= self.driver.title
       print(actual_title)
       WebDriverWait(self.driver, 10).until(EC.title_contains("BlueEye"))
       actual = self.driver.title

       if actual != self.expected_title:
           # make sure folder exists
           shots = Path(__file__).resolve().parent.parent / "Screenshots"
           shots.mkdir(exist_ok=True)
           name = f"test_login_{datetime.now():%Y%m%d_%H%M%S}.png"
           path = (shots / name).resolve()
           saved = self.driver.save_screenshot(str(path))

           # fail with a helpful message
           self.logger.info("**********Verify login test is failed  **********")
           self.logger.error("**********Login failed **********")
           assert False
       # success path
       else:
           assert True
           self.logger.info("**********Verify login test is passed  **********")




