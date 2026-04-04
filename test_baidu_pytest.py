import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    # 不加无头模式，会弹出浏览器窗口
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

def test_baidu_title(driver):
    driver.get("https://www.baidu.com")
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "kw"))
    )
    assert "百度" in driver.title

@pytest.mark.parametrize("keyword", ["pytest", "selenium", "linux"])
def test_baidu_search(driver, keyword):
    driver.get(f"https://www.baidu.com/s?wd={keyword}")
    WebDriverWait(driver, 5).until(
        EC.title_contains(keyword)
    )
    assert keyword in driver.title
