from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com")

input = driver.find_element(By.NAME, "q")
input.send_keys('selenium')
time.sleep(10)

button = driver.find_element(By.CLASS_NAME, 'gN089b')
button.click()

time.sleep(100)
driver.quit()
