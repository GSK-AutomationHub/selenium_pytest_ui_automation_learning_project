import time
import pytest
from selenium.webdriver.common.by import By
from utilities import sync_utility

# site_used_for_current_test = "https://omayo.blogspot.com/"
# option_used_for_current_test = "no"


def test_site_title(setup_and_teardown):
    driver = setup_and_teardown
    print(driver.title)
    if driver.title.__contains__("omayo"):
        print("launch site test passed")
        assert True
    else:
        print("launch site test failed")
        assert False


def test_id_locator(setup_and_teardown):
    driver = setup_and_teardown
    print("ID locator test")
    text_field = driver.find_element(By.ID,"ta1")
    text_field.send_keys("Hello Universe !!")
    time.sleep(1)
    if text_field.get_property('value').__contains__("Hello Universe !!"):
        print("id locator test passed")
        assert True
    else:
        print("id locator test failed")
        assert False


def test_name_locator(setup_and_teardown):
    driver = setup_and_teardown
    print("Name locator test")
    search_text_field = driver.find_element(By.NAME,"q")
    search_text_field.send_keys("Hello Universe !!")
    time.sleep(1)
    if search_text_field.get_property('value').__eq__("Hello Universe !!"):
        print("name locator test passed")
        assert True
    else:
        print("name locator test failed")
        assert False


def test_linked_text_locator(setup_and_teardown):
    driver = setup_and_teardown
    print("Linked text locator test")
    test_link = driver.find_element(By.LINK_TEXT,"theautomatedtester")
    test_link.click()
    time.sleep(1)
    if driver.title.__contains__('Server Error'):
        print("Linked text locator test passed")
        assert True
    else:
        print("Linked text locator test passed")
        assert False

@pytest.mark.thisone
def test_class_name_locator(setup_and_teardown):
    driver = setup_and_teardown
    print("Class name locator test")
    dropdown_btn = driver.find_element(By.CLASS_NAME,"dropbtn")
    dropdown_btn.click()
    droplist = (sync_utility.wait_for_visibility_of_element
                (driver, (By.CSS_SELECTOR,"div.dropdown-content")))
    if droplist.is_displayed():
        print("Class name locator test passed")
        assert True
    else:
        print("Class name locator test failed")
        assert False


def test_xpath_locator(setup_and_teardown):
    driver = setup_and_teardown
    print("Xpath locator test")
    login_Btn = driver.find_element(By.XPATH,"//input[@value='Login']")
    login_Btn.click()
    time.sleep(2)
    alert = driver.switch_to.alert
    print(alert.text)
    alert_text = alert.text
    if alert_text.__contains__("Error Password or Username"):
        alert.dismiss()
        print("Xpath locator test passed")
        assert True
    else:
        alert.dismiss()
        print("Xpath locator test failed")
        assert False