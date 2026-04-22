import pytest
from selenium import webdriver

# ==============================================
# ✅ 你要的格式：字典列表 [{'user':'','pwd':''}]
# ==============================================

# 1. 正常登录数据（正确账号）
account_dic = [
    {'user': '你的正确京东用户名', 'pwd': '你的正确密码'}
]

# 2. 异常登录数据（错误账号 + 用例标题）
fail_account_dic = [
    {'user': 'wrong_user', 'pwd': 'wrong_pwd', 'title': '账号密码都错误'},
    {'user': '', 'pwd': '123456', 'title': '用户名为空'},
    {'user': 'test_user', 'pwd': '', 'title': '密码为空'},
]

# ==============================================
# ✅ 浏览器驱动 fixture（自动运行）
# ==============================================
@pytest.fixture(scope="class", autouse=True)
def jd_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

# ==============================================
# ✅ 给用例调用的 fixture
# ==============================================
@pytest.fixture(scope="session")
def get_account_data():
    return account_dic

@pytest.fixture(scope="session")
def get_fail_account_data():
    return fail_account_dic