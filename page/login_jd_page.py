from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class JDLoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.username_input = (By.ID, "loginname")
        self.password_input = (By.ID, "nloginpwd")
        self.login_btn = (By.ID, "loginsubmit")
        self.error_msg = (By.CLASS_NAME, "msg-error")

    @allure.step("打开京东登录页面")
    def open_login_page(self):
        self.driver.get("https://passport.jd.com/new/login.aspx")

    @allure.step("执行登录：用户名={0}，密码={1}")
    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.username_input)).clear()
        self.driver.find_element(*self.username_input).send_keys(username)

        self.wait.until(EC.visibility_of_element_located(self.password_input)).clear()
        self.driver.find_element(*self.password_input).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

    @allure.step("获取登录失败提示")
    def get_error_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.error_msg)).text
        except:
            return ""

    @allure.step("判断是否登录成功")
    def is_login_success(self):
        return "passport.jd.com" not in self.driver.current_url