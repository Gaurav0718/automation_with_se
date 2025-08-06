from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com")

input = driver.find_element(By.NAME, "q")
input.send_keys('selenium')
time.sleep(5)

button = driver.find_element(By.NAME, "btnK")
button.click()

time.sleep(5)

driver.back()

time.sleep(5)

driver.forward()

time.sleep(5)

driver.quit()
