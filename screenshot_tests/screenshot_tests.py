import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no" or "headless"
# [strictly 'headless' for full_page_screenshot test]

def test_capture_screenshot(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://tutorialsninja.com/demo/index.php")
    # verify_capturing_webelement_screenshot(driver)
    # verify_capturing_page_section_screenshot(driver)
    # verify_capturing_page_screenshot(driver)
    # verify_capturing_page_screenshot_as_a_file(driver)
    verify_capturing_full_page_screenshot(driver)


def verify_capturing_webelement_screenshot(driver):
    slideshow = driver.find_element(By.ID, "slideshow0")
    slideshow.screenshot(".\\screenshot_tests\\slide-show.png")

def verify_capturing_page_section_screenshot(driver):
    featured_products = driver.find_element(By.XPATH,"(//div[@class='row'])[3]")
    featured_products.screenshot(".\\screenshot_tests\\featured-products.png")

def verify_capturing_page_screenshot(driver):
    driver.save_screenshot(".\\screenshot_tests\\home-page.png")

def verify_capturing_page_screenshot_as_a_file(driver):
    my_account_menu = driver.find_element(By.XPATH, "//a[@title='My Account']")
    action = ActionChains(driver)
    action.click(my_account_menu).perform()
    time.sleep(1)
    register_menu = driver.find_element(By.LINK_TEXT, "Register")
    action.move_to_element(register_menu).click(register_menu).perform()
    time.sleep(1)
    driver.get_screenshot_as_file(".\\screenshot_tests\\register-page.png")

def verify_capturing_full_page_screenshot(driver):
    '''Step-1: Use browser headless mode ONLY
    opt = Options()
    opt .add_argument("- - headless")
    driver=webdriver.Chrome(options=opt)

    Step-2: Get page width & height
    p-width = desktop> right click> display resolution
    p-height = driver.execute_script(JS Code)

    Step-3: Set window to full page size
    driver.set_window_size(p-width, p-height)

    Step-4: Create page_body web-element
    p-body = driver.find_element(By.TAG-NAME,"body")

    Step-5: Take page_body screenshot
    p-body.screenshot(path\name.pg)'''
    driver.get("https://omayo.blogspot.com/")
    width = 1366
    height = driver.execute_script("return Math.max(document.body.scrollHeight,"
                                     "document.body.offsetHeight,"
                                     "document.documentElement.clientHeight,"
                                     "document.documentElement.scrollHeight,"
                                     "document.documentElement.offsetHeight);")
    driver.set_window_size(width,height)
    page_body = driver.find_element(By.TAG_NAME,"body")
    page_body.screenshot(".\\screenshot_tests\\full-page-snap.png")