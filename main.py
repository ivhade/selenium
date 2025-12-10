from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_driver_path = "/Users/maureenoyakhilome/Downloads/chromedriver_mac_arm64"
from selenium.webdriver.chrome.service import Service

# the above code is setting up and installing selenium and chrome driver


options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options, service=Service(executable_path=chrome_driver_path, log_path="NUL"))
driver.get(
    "https://www.amazon.de/Vitamin-D3-Gummib%C3%A4rchen-Alternative-Zusatzstoffe/dp/B09PS3MYQK/ref=sr_1_36?__mk_de_DE=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=2K691Z5MXM1IR&keywords=vitamin+d+chewable+tablets&qid=1682197218&rdc=1&sprefix=vitamin+d+chewable+tablets+%2Caps%2C84&sr=8-36")

"""driver.close() closes the page, driver.quit() closes the entire program. don'T forget to add it to the end of the code."""

# m = driver.find_element(by="id", value='sns-base-price')
# print(m.text)
css_sel = driver.find_element(by="xpath", value="/html/body")

print(css_sel.text)
"""a-m-de a-aui_72554-c a-aui_accordion_a11y_role_354025-t1 a-aui_killswitch_csa_logger_372963-c a-aui_pci_risk_banner_210084-c a-aui_preload_261698-c a-aui_rel_noreferrer_noopener_309527-c a-aui_template_weblab_cache_333406-c a-aui_tnr_v2_180836-c a-meter-animate"""
driver.quit()