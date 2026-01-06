import dotenv
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

load_dotenv()

@pytest.fixture()
def setup_and_teardown(option,site):
    driver = site_selection(get_driver_instance(option),site)
    yield driver
    driver.quit()

def get_driver_instance(option):
    driver = option_selection(option)
    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver

def site_selection(driver, site):
    if site.lower().__contains__("omayo"):
        site = dotenv.get_key("config/.env", "OMAYO_URL")
        driver.get(site)
    elif site.lower().__contains__("ninja"):
        site = dotenv.get_key("config/.env", "NINJA_URL")
        driver.get(site)
    elif site.lower().__contains__("alert"):
        site = dotenv.get_key("config/.env", "ALERT_URL")
        driver.get(site)
    elif site.lower().__contains__("location"):
        site = dotenv.get_key("config/.env", "LOCATION_URL")
        driver.get(site)
    elif site.lower().__contains__("modal"):
        site = dotenv.get_key("config/.env", "MODAL_URL")
        driver.get(site)
    elif site.lower().__contains__("none"):
        return driver
    else:
        print("Invalid site option entered")
    return driver

def option_selection(option):
    opt = Options()
    if option.lower().__contains__("maximized"):
        opt.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=opt)
    elif option.lower().__contains__("fullpage"):
        opt.add_argument("--kiosk")
        driver = webdriver.Chrome(options=opt)
    elif option.lower().__contains__("headless"):
        opt.add_argument("--headless")
        driver = webdriver.Chrome(options=opt)
    elif option.lower().__contains__("popup"):
        opt.add_argument("--disable-notification")
        #driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()),options=opt)
        driver = webdriver.Chrome(options=opt)
    elif option.lower().__contains__("infobar"):
        opt.add_argument("--disable-blink-features=AutomationControlled")
        opt.add_experimental_option("excludeSwitches",["enable-automation"])
        opt.add_experimental_option("useAutomationExtension", False)
        #driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()),options=opt)
        driver = webdriver.Chrome(options=opt)
    elif option.lower().__contains__("no"):
        #driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        driver = webdriver.Chrome()
    else:
        print("Invalid Option Selected")
    return driver

def pytest_addoption(parser):
    parser.addoption("--site")
    parser.addoption("--option")

@pytest.fixture()
def site(request):
    return request.config.getoption("site")

@pytest.fixture()
def option(request):
    return request.config.getoption("option")