from selenium import webdriver
from selenium.webdriver.chrome.service import Service

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options, service=Service(executable_path=chrome_driver_path, log_path="NUL"))
driver.get("https://www.python.org")

# use .before class selector value because its a class we are callling
event_times = driver.find_elements(by = "css selector", value= ".event-widget time")
event_names = driver.find_elements(by="css selector", value= ".event-widget li a")

times = [item.text for item in event_times]
names = [item.text for item in event_names]

data = dict(zip(times,names))
print(data)

driver.quit()