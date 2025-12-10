from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import csv
import numpy as np
import pandas
import time

from selenium.webdriver.support.wait import WebDriverWait

# automating google forms submission with python
chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"
see = webdriver.ChromeOptions()
see.add_argument("--disable-blink-features=AutomationControlled")
see.add_experimental_option("excludeSwitches", ["enable-automation"])
see.add_experimental_option("useAutomationExtension", False)

see.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=see, service=Service(executable_path=chrome_driver_path, log_path="NUL"))

driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

"""
LINK = "https://www.zillow.com/beverly-hills-ca/rentals/?searchQueryState=%7B%22pagination%22%3A%7B%7D%2C%22mapBounds%22%3A%7B%22north%22%3A34.66628501122812%2C%22east%22%3A-118.17980743750002%2C%22south%22%3A33.494771816159634%2C%22west%22%3A-118.61926056250002%7D%2C%22mapZoom%22%3A9%2C%22regionSelection%22%3A%5B%7B%22regionId%22%3A10389%2C%22regionType%22%3A6%7D%5D%2C%22isMapVisible%22%3Afalse%2C%22filterState%22%3A%7B%22price%22%3A%7B%22min%22%3A900000%2C%22max%22%3A1203183%7D%2C%22beds%22%3A%7B%22min%22%3A3%7D%2C%22baths%22%3A%7B%22min%22%3A2%7D%2C%22fore%22%3A%7B%22value%22%3Afalse%7D%2C%22mp%22%3A%7B%22min%22%3A4488%2C%22max%22%3A6000%7D%2C%22auc%22%3A%7B%22value%22%3Afalse%7D%2C%22nc%22%3A%7B%22value%22%3Afalse%7D%2C%22fr%22%3A%7B%22value%22%3Atrue%7D%2C%22fsbo%22%3A%7B%22value%22%3Afalse%7D%2C%22cmsn%22%3A%7B%22value%22%3Afalse%7D%2C%22fsba%22%3A%7B%22value%22%3Afalse%7D%7D%2C%22isListVisible%22%3Atrue%7D"
buy_links = []
prices = []
address = []
driver.get(LINK)
listings = driver.find_elements(by="class name", value="property-card-data")

for lists in listings:
    prices.append(lists.find_element(by="tag name", value="span").text)
    address.append(lists.find_element(by="tag name", value="address").text)
    buy_links.append(lists.find_element(by="tag name", value="a").get_attribute("href"))

print(prices)
print(buy_links)
print(address)

lists = [prices, address, buy_links]
numpy_array = np.array(lists)

# I used Numpy in picking the same index of the lists in making a new list
transpose = numpy_array.T
transpose_list = transpose.tolist()

print(transpose_list)
with open("house rental.csv","w") as house_rental:
    csvwriter = csv.writer(house_rental)
    csvwriter.writerow(["Prices", "Details", "Link"])
    for do in transpose_list:
        csvwriter.writerow(do)

"""
# I used the above code in getting the information from the website, now i need to put it on google form
# DF.loc[index] gets the row by dataframe index and returned it according to title and data so i made it into a dictionary


driver.get(
    "https://docs.google.com/forms/d/e/1FAIpQLSfiA_tzaNMBnD5NfGTvHnV-aYR-lTUs70SHOR8lgMFEmP-xiQ/viewform?usp=sf_link")

data = pandas.read_csv("house rental.csv")
price= []
detail=[]
Link=[]
for n in range(0, 9):
    responses = []
    prices = dict(data.loc[n])['Prices']
    details = dict(data.loc[n])['Details']
    link = dict(data.loc[n])['Link']
    price.append(prices)
    detail.append(details)
    Link.append(link)


time.sleep(5)
for i in range(len(price)):
    driver.find_element(by="xpath",value="//*[@id='mG61Hd']/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input").send_keys(detail[i])
    driver.find_element(by="xpath",value="//*[@id='mG61Hd']/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input").send_keys(price[i])
    driver.find_element(by="xpath",value="//*[@id='mG61Hd']/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input").send_keys(Link[i])
    driver.find_element(by="xpath",value="//*[@id='mG61Hd']/div[2]/div/div[3]/div[1]/div[1]/div/span/span").click()
    another_response = driver.find_element(by="link text", value="Weitere Antwort senden")

    another_response.click()




# mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(1) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP


"""def f11_form(inputs):
    textareaboxes = driver.find_elements(by="tag name", value="input")
    time.sleep(5)
    for value in range(len(textareaboxes)):
        textareaboxes[value].send_keys(inputs[value])

    submit = driver.find_element(by="name", value="Senden")
    submit.click()

    time.sleep(1)
    another_response = driver.find_element(by="link text", value="Weitere Antwort senden")

    another_response.click()



    driver.find_element(by="tag name", value="input").send_keys(data[el])

    submit = driver.find_element(by="name", value="Senden")
    submit.click()

    time.sleep(1)
    another_response = driver.find_element(by="link text", value="Weitere Antwort senden")

    another_response.click()

textareaboxes = driver.find_elements(by="tag name", value="input")

time.sleep(5)
for value in range(len(textareaboxes)):
    textareaboxes[value].send_keys(input_array[value])

    submit = driver.find_element(by="css selector", value=".Fxmcue")
    submit.click()

    time.sleep(1)
    another_response = driver.find_element(by="link text", value="Weitere Antwort senden")

    another_response.click()

driver.close()"""

# <span class="NPEfkd RveJvd snByac">Senden</span>
"""time.sleep(1)

answers = driver.find_elements(by="class name", value="zHQkBf")
for answer in answers:
    answer.send_keys()
<input type="text" class="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="off" tabindex="0" aria-labelledby="i5" aria-describedby="i6 i7" dir="auto" data-initial-dir="auto" data-initial-value="">

< input
type = "text"


class ="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="off" tabindex="0" aria-labelledby="i9" aria-describedby="i10 i11" dir="auto" data-initial-dir="auto" data-initial-value="" >"""
