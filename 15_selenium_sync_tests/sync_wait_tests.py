import time
from selenium.webdriver.common.by import By
from utilities.sync_utility import *

# site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

def test_visibility_of_element_sync(setup_and_teardown):
    driver = setup_and_teardown
    dropdown_btn = driver.find_element(By.CSS_SELECTOR,"button.dropbtn")
    dropdown_btn.click()
    flipkart_drop_list_option = wait_for_visibility_of_element(driver,(By.LINK_TEXT,"Flipkart"))
    if flipkart_drop_list_option.is_displayed():
        flipkart_drop_list_option.click()
        time.sleep(1)
        assert driver.current_url.__contains__("flipkart")


def test_presence_of_element_sync(setup_and_teardown):
    driver = setup_and_teardown
    hidden_btn = wait_for_presence_of_element(driver,(By.XPATH,"//h2[text()='Hidden Button']"))
    assert hidden_btn.is_displayed()


def test_element_clickable_sync(setup_and_teardown):
    driver = setup_and_teardown
    check_this_btn = driver.find_element(By.XPATH,"//button[text()='Check this']")
    check_this_btn.click()
    mr_option_checkbox = wait_for_element_to_be_clickable(driver,(By.ID,"dte"))
    if mr_option_checkbox.is_enabled():
        mr_option_checkbox.click()
    else:
        print("mr.option checkbox is still not enabled")
    assert mr_option_checkbox.is_selected()


def test_alert_present_sync(setup_and_teardown):
    driver = setup_and_teardown
    getAlert_btn = driver.find_element(By.ID,"alert1")
    getAlert_btn.click()
    time.sleep(2)
    info_alert = wait_for_alert(driver)
    assert info_alert.text.__eq__("Hello")
    info_alert.accept()


def test_element_invisibility_sync(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    start_btn = driver.find_element(By.XPATH,"//div[@id='start']/button")
    start_btn.click()
    progress_bar = wait_for_element_to_be_invisible(driver,(By.XPATH,"//div[@id='loading']"))
    if progress_bar:
        content = driver.find_element(By.XPATH, "//div[@id='finish']/h4")
        assert content.text == "Hello World!"
    else:
        print("progress bar is still not resumed")
