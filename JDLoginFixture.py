import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 定义 fixture，接收 params 参数
@pytest.fixture(scope="session", params=[
    {"username": "账号1", "password": "密码1"},
    {"username": "账号2", "password": "密码2"},
])
def jd_login(request):
    # 从 request.param 中获取账号密码
    user_info = request.param
    username = user_info["username"]
    password = user_info["password"]

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.jd.com/")
    time.sleep(5)

    iframe = driver.find_element(By.ID, "login2025-content")
    driver.switch_to.frame(iframe)
    try:
        WebDriverWait(driver,15).until(EC.element_to_be_clickable((By.ID, 'pwd-login'))).click()
    except Exception as e:
        print(f"切换失败: {str(e)}")

    # 使用 fixture 传入的账号密码登录
    time.sleep(5)
    driver.find_element(By.ID, "loginname").send_keys(username)
    driver.find_element(By.ID, "nloginpwd").send_keys(password)
    driver.find_element(By.ID, "loginsubmit").click()

    # 等待登录成功
    #WebDriverWait(driver, 15).until(EC.title_contains("京东"))

    yield driver

    driver.quit()