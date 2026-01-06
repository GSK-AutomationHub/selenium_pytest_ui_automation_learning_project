import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None" or "omayo"
# option_used_for_current_test = "no"

def test_window_handle(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://omayo.blogspot.com/")
    parent_window_id = driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Open a popup window").click()
    windows = driver.window_handles
    for window in windows:
        driver.switch_to.window(window)
        time.sleep(3)
        if driver.title.__contains__("New Window"):
            time.sleep(3)
            print(driver.title)
            popup_window_content = driver.find_element(By.CSS_SELECTOR, "div.example")
            assert popup_window_content.is_displayed()
            driver.close()
            break
    driver.switch_to.window(parent_window_id)
    print(driver.title)
    text_area = driver.find_element(By.ID, "ta1")
    text_area.send_keys("Hello Universe !!")
    return text_area.get_property('value').__contains__("Hello Universe !!")

def test_tab_handle(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://omayo.blogspot.com/")
    parent_window_id = driver.current_window_handle
    action = ActionChains(driver)
    selenium_tutorial_link = driver.find_element(By.XPATH,"//a[@id='link2']")
    action.key_down(Keys.CONTROL).click(selenium_tutorial_link).key_up(Keys.CONTROL).perform()
    windows = driver.window_handles
    for window in windows:
        driver.switch_to.window(window)
        if driver.title.__contains__("Selenium143"):
            driver.find_element(By.LINK_TEXT, "What is Selenium?").click()
            window_title = driver.title
            print(window_title)
            assert window_title.__contains__("What is Selenium?")
            driver.close()
            break
        else:
            print(driver.title)
    driver.switch_to.window(parent_window_id)
    text_area = driver.find_element(By.ID, "ta1")
    text_area.clear()
    text_area.send_keys("Hello Universe !!")
    return  text_area.get_property('value').__contains__("Hello Universe !!")

def test_new_window_handle(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://omayo.blogspot.com/")
    driver.switch_to.new_window("window")
    driver.get("http://www.selenium143.blogspot.com/")
    windows = driver.window_handles
    window_title = None
    for window in windows:
        driver.switch_to.window(window)
        time.sleep(1)
        print(driver.title)
        window_title = driver.title
    return window_title.__contains__("What is Selenium?") or window_title.__contains__("omayo")

def test_new_tab_handle(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://omayo.blogspot.com/")
    driver.switch_to.new_window("tab")
    driver.get("http://www.selenium143.blogspot.com/")
    windows = driver.window_handles
    window_title = None
    for window in windows:
        driver.switch_to.window(window)
        time.sleep(1)
        print(driver.title)
        window_title = driver.title
    return window_title.__contains__("What is Selenium?") or window_title.__contains__("omayo")