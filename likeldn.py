from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium.webdriver.support.wait import WebDriverWait

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"
see = webdriver.ChromeOptions()
see.add_argument("--disable-blink-features=AutomationControlled")
see.add_experimental_option("excludeSwitches", ["enable-automation"])
see.add_experimental_option("useAutomationExtension", False)

see.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=see, service=Service(executable_path=chrome_driver_path, log_path="NUL"))

driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

LINK = "https://www.linkedin.com/jobs/search/?f_LF=f_AL&geoId=102257491&keywords=python%20developer&location=London%2C%20England%2C%20United%20Kingdom&redirect=false&position=1&pageNum=0"
driver.get(LINK)

driver.find_element(by="xpath", value="/html/body/div[3]/header/nav/div/a[2]").click()
driver.find_element(by="xpath", value="/html/body/div/main/div[3]/div[1]/form/div[1]/input").send_keys(
    "umiva_maureen@yahoo.com")
driver.find_element(by="xpath", value="/html/body/div/main/div[3]/div[1]/form/div[2]/input").send_keys("Joachim1",
                                                                                                       Keys.ENTER)
time.sleep(5)

driver.find_element(by="link text", value="Python Software Developer").click()
driver.find_element(by="css selector",value=".mt5 .jobs-save-button").click()



# lists = driver.find_elements(by="class name", value="jobs-search-results-list")
"""b_titles = []
n = driver.find_elements(by="css selector", value=".job-card-list__title")
for o in n:
    job_titles.append(o.text)
    if o == "Python Software Developer":
        driver.find_element(by="link text", value="o.text").click()"""




# <a data-control-id="TDEIXGbFs+bcaceH0Oplxg==" tabindex="0" href="/jobs/view/3595254021/?eBP=JOB_SEARCH_ORGANIC&amp;refId=Km6GsdsK%2BjGfeuZt9FxXpw%3D%3D&amp;trackingId=TDEIXGbFs%2BbcaceH0Oplxg%3D%3D&amp;trk=flagship3_search_srp_jobs" id="ember132" class="disabled ember-view job-card-container__link job-card-list__title" aria-label="Python Software Developer">
