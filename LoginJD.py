from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
#打开京东
driver = webdriver.Chrome()  # 自动下载驱动
driver.get("https://www.jd.com/")
driver.maximize_window ()
time.sleep(5)

# 切换到登录iframe
iframe = driver.find_element(By.ID, "login2025-content")
driver.switch_to.frame(iframe)

pwd_login=driver.find_element(By.ID,'pwd-login')
pwd_login.click()

time.sleep(5)
login_name=driver.find_element(By.ID,'loginname')
login_name.send_keys('176084622206')

login_pwd=driver.find_element(By.ID,'nloginpwd')
login_pwd.send_keys('Renyang3007&')

time.sleep(5)
login_submit=driver.find_element(By.ID,'loginsubmit')
login_submit.click()


time.sleep(5)

# 方法1：直接跳转（推荐）
driver.get("https://www.jd.com/")


# 方法3：刷新当前页
driver.refresh()
driver.execute_script("window.scrollBy(0, 800);")

try:
    wait = WebDriverWait(driver, 60)
    # 定位商品名称
    goods_item = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '(//a[@class="more2_lk"])[1]')
        )
    )

    # 获取文本
    driver.execute_script("arguments[0].click();", goods_item)
    if '羽绒服' in goods_item.text:
        print('ok')
    else:
        print('ng')



except NoSuchElementException:
    print("未找到该商品标题元素")

except TimeoutException:
    print("等待元素超时")

except Exception as e:
    print("异常：", str(e))
