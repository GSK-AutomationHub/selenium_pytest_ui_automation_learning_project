import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.service import Service
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.options import Options
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager

def get_chrome_browser_mode(mode):
    driver = None
    if mode.lower() == 'service':
        path = r'C:\Drivers\chromedriver.exe'
        serv_obj = Service(path)
        driver = webdriver.Chrome(service=serv_obj)
        driver.maximize_window()
    elif mode.lower() =='direct':
        driver = webdriver.Chrome()
        driver.maximize_window()
    elif mode.lower() == 'manager':
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        driver.maximize_window()
    elif mode.lower() == 'headless':
        opt = Options()
        opt.add_argument("--headless")
        driver = webdriver.Chrome(options=opt)
    else:
        print("Invalid mode submission")
    return driver

def get_edge_browser_mode(mode):
    driver = None
    if mode.lower() == 'service':
        serv_obj = Service("C:\\Drivers\\msedgedriver.exe")
        driver = webdriver.Edge(service=serv_obj)
        driver.maximize_window()
    elif mode.lower() =='direct':
        driver = webdriver.Edge()
        driver.maximize_window()
    elif mode.lower() == 'manager':
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        driver.maximize_window()
    elif mode.lower() == 'headless':
        opt = Options()
        opt.add_argument("--headless")
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=opt)
    else:
        print("Invalid mode submission")
    return driver

def get_firefox_browser_mode(mode):
    driver = None
    if mode.lower() == 'service':
        serv_obj = Service("C:\\Drivers\\geckodriver.exe")
        opt = Options()
        opt.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
        driver = webdriver.Firefox(service=serv_obj, options=opt)
        driver.maximize_window()
    elif mode.lower() == 'direct':
        opt = Options()
        opt.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
        driver = webdriver.Firefox(options=opt)
        driver.maximize_window()
    elif mode.lower() == 'manager':
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        driver.maximize_window()
    elif mode.lower() == 'headless':
        opt = Options()
        opt.add_argument("--headless")
        driver = webdriver.Firefox(options=opt)
    else:
        print("Invalid mode submission")
    return driver