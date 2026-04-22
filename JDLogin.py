from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import allure

class JDLogin:

    def __init__(self,timeout=15):
        self.driver=webdriver.Chrome()
        self.driver.maximize_window()
        self.url='http://www.jd.com'
        self.wait=WebDriverWait(self.driver,timeout)
        self.tok = 1

    def open_page(self):
        self.driver.get(self.url)
        time.sleep(5)


    def check_to_login_tab(self):
        # 切换到登录iframe
        iframe = self.driver.find_element(By.ID, "login2025-content")
        self.driver.switch_to.frame(iframe)
        try:
            self.wait.until(EC.element_to_be_clickable((By.ID, 'pwd-login'))).click()
        except Exception as e:
            print(f"切换失败: {str(e)}")

    def input_username(self,user_name):
        username=self.driver.find_element(By.ID,'loginname')
        username.send_keys(user_name)


    def input_pwd(self, jd_pwd):
        pwd = self.driver.find_element(By.ID, 'nloginpwd')
        pwd.send_keys(jd_pwd)

    def login_submit(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.ID, 'loginsubmit'))).click()
        except Exception as e:
            print(f"click失败: {str(e)}")


    def loginWithPwdAndUsername(self,username,pwd):
        self.open_page()
        self.check_to_login_tab()
        time.sleep(5)
        self.input_username(username)
        self.input_pwd(pwd)
        time.sleep(5)
        self.login_submit()
        self.driver.save_screenshot('a.png')


if __name__ == '__main__':
    jd = JDLogin()
    jd.loginWithPwdAndUsername('123','666')