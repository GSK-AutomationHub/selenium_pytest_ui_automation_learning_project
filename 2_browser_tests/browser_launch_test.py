import time
from site_selection import get_site
from browser_mode_selection import *

def browsr_launch_test(browser,mode,site):
    driver = open_site = None
    if browser.lower() == 'chrome':
        driver = get_chrome_browser_mode(mode)
    elif browser.lower() == 'edge':
        driver = get_edge_browser_mode(mode)
    elif browser.lower() == 'firefox':
        driver = get_firefox_browser_mode(mode)
    else:
        print("Invalid browser mode selection")
    open_site = get_site(site)
    driver.get(open_site)
    driver.maximize_window()
    time.sleep(2)
    print(driver.title)
    driver.close()

browsr_launch_test('chrome','service','saucedemo')