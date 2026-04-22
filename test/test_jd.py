import pytest
import allure
from page.login_jd_page import JDLoginPage
import time

@allure.feature("京东登录模块")
class TestJDLogin:

    # ==============================
    # 正常登录：调用 conftest 字典列表
    # ==============================
    @allure.story("正常登录")
    @allure.title("京东正常登录测试用例")
    @pytest.mark.parametrize("account_data", pytest.lazy_fixture("get_account_data"))
    def test_jd_login_success(self, jd_driver, account_data):
        # 从 conftest 字典里直接取 user 和 pwd
        username = account_data['user']
        password = account_data['pwd']

        login_page = JDLoginPage(jd_driver)
        login_page.open_login_page()
        login_page.login(username, password)
        time.sleep(2)
        assert login_page.is_login_success() is True

    # ==============================
    # 异常登录：调用 conftest 字典列表
    # ==============================
    @allure.story("异常登录")
    @allure.title("京东异常登录：{title}")
    @pytest.mark.parametrize("fail_data", pytest.lazy_fixture("get_fail_account_data"))
    def test_jd_login_fail(self, jd_driver, fail_data):
        # 字典取值
        username = fail_data['user']
        password = fail_data['pwd']
        case_title = fail_data['title']

        login_page = JDLoginPage(jd_driver)
        login_page.open_login_page()
        login_page.login(username, password)
        time.sleep(1)

        error = login_page.get_error_text()
        assert len(error) > 0