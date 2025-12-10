from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"
see = webdriver.ChromeOptions()
see.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=see, service=Service(executable_path=chrome_driver_path, log_path="NUL"))

driver.get("https://www.seleniumeasy.com/")
driver.find_element(by="id",value="downButton" )

