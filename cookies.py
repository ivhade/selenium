from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.common import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"

see = webdriver.ChromeOptions()
see.add_argument("--disable-blink-features=AutomationControlled")
see.add_experimental_option("excludeSwitches", ["enable-automation"])
see.add_experimental_option("useAutomationExtension", False)

see.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=see, service=Service(executable_path=chrome_driver_path, log_path="NUL"))

driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

driver.get("https://orteil.dashnet.org/cookieclicker/")
# waiting here and there helps the server
driver.implicitly_wait(3)

# consent
driver.find_element(by="css selector", value=".fc-button-label").click()
lan = driver.find_elements(by="xpath", value="//*[@id='langSelect-DE']")
for elements in lan:
    elements.click()

Game = True
"""
try:
    button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, 'bigCookie')))

except StaleElementReferenceException:
    driver.quit()"""
# been able to get the price
"""test = driver.find_elements(by="css selector", value=".content .productName")
ids = []
for el in test:
    ids.append(el.get_attribute("id"))"""
ids = [driver.find_element(by="id", value="productName" + str(i)) for i in range(0, 20)]

button = driver.find_element(by="id", value="bigCookie")

while Game:
    good_item = []
    button.click()

    try:
        cookies = driver.find_element(by="id", value="cookies")
        ans = cookies.text.split()
        cookie = ans[0]
        print(cookie)
        goods = [driver.find_element(by="id", value="productPrice" + str(i)) for i in range(0, 20)]
        for good in goods:
            good_item.append(good)
        list_item = dict(zip(ids, good_item))
        for k, v in list_item.items():
            if cookie == v.text:
                print(k)
                for but in driver.find_elements(by="css selector", value=".productName"):
                    if but.get_attribute("id") == k:
                        but.click()




    except IndexError:
        driver.quit()

"""
score = 0
obj = []
price = []
while Game:

    run_test.click()
    score += 1

    try:
        store = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.product span')))

        for prices in store:
            t = prices.text
            obj.append(t)
        for o in obj:
            try:
                price.append(int(o))
            except BaseException:
                pass


    except StaleElementReferenceException:
        driver.quit()


    finally:
        for  numbers in price:
            if score == numbers:
                print("yes")



test = driver.find_elements(by="css selector", value=".content .productName")
ids = []
for el in test:
    ids.append(el.get_attribute("id"))
print(ids)

cookies = driver.find_element(by="id", value="cookies")
ans= cookies.text.split()

if ans == cookies.text.split():
    try:
        cookie = ans[0]
        print(cookie)


    except IndexError:
        driver.quit()

test = driver.find_elements(by="css selector", value=".content .productName")
ids = []
for el in test:
    ids.append(el.get_attribute("id"))

goods = [driver.find_element(by="id", value="productPrice" + str(i)) for i in range(0, 20)]
for good in goods:
    print(good.text)
"""

# trying to get the number of cookies


# <div id="cookies" class="title">18 Kekse<div id="cookiesPerSecond">per second: 0</div></div>
# cookies
# sectionLeft

# pan: get scores , check the list of prices, then click.
# <div class="product locked disabled" onmouseout="Game.tooltip.shouldHide=1;" onmouseover="Game.tooltip.dynamic=1;Game.tooltip.draw(this,function(){return Game.ObjectsById[1].tooltip();},'store');Game.tooltip.wobble();" id="product1"><div class="icon off" id="productIconOff1" style="background-position: -64px -64px;"></div><div class="icon" id="productIcon1" style="background-position: 0px -64px;"></div><div class="content"><div class="lockedTitle">???</div><div class="title productName" id="productName1">Oma</div><span class="priceMult" id="productPriceMult1"></span><span class="price" id="productPrice1">100</span><div class="title owned" id="productOwned1"></div></div></div>
