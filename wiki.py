import driver as driver
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common import keys
from selenium.webdriver.common.keys import Keys

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"
see = webdriver.ChromeOptions()
see.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=see, service=Service(executable_path=chrome_driver_path, log_path="NUL"))

driver.get("https://de.wikipedia.org/wiki/Wikipedia:Hauptseite")

"""num = driver.find_elements(by="css selector", value=".center a")
num1= list(num)
for things in num1:
    if things == num1[4]:
        print(things.text)"""

# geographie = driver.find_element(by="link text",value="Geographie").click()
# directly typing what you want on a site
search = driver.find_element(by="name", value="search")
search.send_keys("python", Keys.ENTER)

# <a href="/wiki/Spezial:Statistik" title="Spezial:Statistik">2.796.554</a>
driver.quit()