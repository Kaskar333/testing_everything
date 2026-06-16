from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys



browser  = webdriver.Chrome()
browser.maximize_window()
browser.get("https://testpages.eviltester.com/pages/basics/basic-web-page/")
browser.find_element(By.ID, 'button1').click()
browser.explicitly_wait(5000)
browser.find_element(By.ID, 'click-message').is_displayed()
getParagraph = browser.find_element(By.ID, 'click-message').text
print(getParagraph)

browser.close
