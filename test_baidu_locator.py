from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options

options = Options()
options.add_argument("--headless")

driver=webdriver.Firefox(options=options)

driver.get("http:/www.baidu.com")

elem1 = driver.find_element(By.ID,"kw")
print(elem1.tag_name)

elem2 = driver.find_element(By.NAME,"wd")
print(elem2.get_attribute("name"))

elem3 = driver.find_element(By.CSS_SELECTOR,"#su")
print(elem3.get_attribute("class"))

elem4 = driver.find_element(By.XPATH,"//input[@value='百度一下']")
print(elem4.tag_name)

driver.quit()
