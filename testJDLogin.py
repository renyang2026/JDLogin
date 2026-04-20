import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import JDLoginFixture
import JDLogin

class Test_JDLogin:


    def test_JDlogin(self,jd_login):
        driver=jd_login
        driver.get("https://www.jd.com/")
        assert "我的订单" in driver.title


    def test_login_two(self):
        jd = JDLogin()
        jd.loginWithPwdAndUsername('123', '666')
        assert 1==1





