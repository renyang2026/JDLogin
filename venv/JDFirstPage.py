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

# 等待元素出现，最多等10秒
wait = WebDriverWait(driver,60)
search_input = wait.until(
    EC.presence_of_element_located((By.XPATH, '//input[@aria-label="搜索"]'))
)




# ===================== 核心：带 try except 识别元素 =====================
try:
    # 等待 + 定位商品卡片（最稳写法）
    wait = WebDriverWait(driver, 60)
    goods_item = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, '(//a[@class="more2_lk"])[1]')
        )
    )

    # 识别成功 → 执行操作
    print("✅ 商品元素识别成功！")
    print("商品链接：", goods_item.get_attribute("href"))
    print("商品标题：", goods_item.get_attribute("title"))

    # 点击商品
    goods_item.click()
    print("✅ 已点击商品")

except NoSuchElementException:
    # 元素不存在时触发
    print("❌ 错误：未找到商品元素 <a class='more2_lk'>")

except TimeoutException:
    # 等待超时（页面加载慢）
    print("❌ 错误：等待超时，元素未加载出来")

except Exception as e:
    # 其他未知错误
    print("❌ 识别元素时发生异常：", str(e))