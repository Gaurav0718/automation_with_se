from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://www.amazon.in')
driver.maximize_window()
time.sleep(5)  # Usually 5 seconds is enough

search_box = driver.find_element(By.XPATH, "//input[@id='twotabsearchtextbox']")
search_box.send_keys("Iphones")
time.sleep(5)
button = driver.find_element(By.XPATH, "//input[@id='nav-search-submit-button']").click()
time.sleep(5)

list = driver.find_elements(By.XPATH, "//div[@class='a-size-medium a-color-base a-text-normal']")
print(str(len(list)) + "products found")

for i in list:
    print(i.text)
