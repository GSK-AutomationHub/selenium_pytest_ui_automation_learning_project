import time

import pytest
from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "https://omayo.blogspot.com/"
# option_used_for_current_test = "no"

def test_button_click(setup_and_teardown):
    driver = setup_and_teardown
    print("button click test")
    login_Btn = driver.find_element(By.XPATH, "//input[@value='Login']")
    login_Btn.click()
    time.sleep(2)
    alert = driver.switch_to.alert
    print(alert.text)
    alert_text = alert.text
    if alert_text.__contains__("Error Password or Username"):
        alert.dismiss()
        print("button click test passed")
        assert True
    else:
        alert.dismiss()
        print("button click test failed")
        assert False


def test_link_click(setup_and_teardown):
    driver = setup_and_teardown
    print("link click test")
    test_link = driver.find_element(By.LINK_TEXT, "theautomatedtester")
    test_link.click()
    time.sleep(1)
    if driver.title.__contains__('Server Error'):
        print("link click test passed")
        assert True
    else:
        print("link click test passed")
        assert False


def test_text_area_click(setup_and_teardown):
    driver = setup_and_teardown
    print("text area click test")
    text_field = driver.find_element(By.ID, "ta1")
    text_field.send_keys("Hello Universe !!")
    time.sleep(1)
    if text_field.get_property('value').__contains__("Hello Universe !!"):
        print("text area click test passed")
        assert True
    else:
        print("itext area click test failed")
        assert False


def test_text_field_click(setup_and_teardown):
    driver = setup_and_teardown
    print("text field click test")
    search_text_field = driver.find_element(By.NAME, "q")
    search_text_field.send_keys("Hello Universe !!")
    time.sleep(1)
    if search_text_field.get_property('value').__eq__("Hello Universe !!"):
        print("text field click test passed")
        assert True
    else:
        print("text field click test failed")
        assert False


def test_checkbox_click(setup_and_teardown):
    driver = setup_and_teardown
    print("checkbox click test")
    checkboxes = driver.find_elements(By.XPATH,"//input[starts-with(@id,'checkbox')]")
    for checkbox in checkboxes:
        name = checkbox.get_attribute('value')
        if not checkbox.is_selected():
            time.sleep(2)
            checkbox.click()
            print(f"{name} checkbox is now checked")
            if checkbox.is_selected():
                time.sleep(2)
                print("checkbox click test passed")
            else:
                print("checkbox click test failed")
                assert False
        else:
            print(f"{name} checkbox is already checked")



def test_dropdown_click(setup_and_teardown):
    driver = setup_and_teardown
    print("checkbox click test")
    newsletter_dropdown = driver.find_element(By.ID, "drop1")
    newsletter_dropdown.click()
    droplist_option = wait_for_visibility_of_element(driver,(By.ID,"ironman3"))
    if droplist_option.is_displayed():
        print("checkbox click test passed")
        assert True
    else:
        print("checkbox click test failed")
        assert False
    time.sleep(1)
