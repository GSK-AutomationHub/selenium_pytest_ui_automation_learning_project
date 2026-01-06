import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

def test_stale_element_exception(setup_and_teardown):
    driver = setup_and_teardown
    assert stale_element_exception(driver)
    assert stale_element_exception_handling(driver)

def stale_element_exception(driver):
    text_field = driver.find_element(By.ID, "ta1")
    text_field.send_keys("Hello Universe !!")
    time.sleep(1)
    test_link = driver.find_element(By.LINK_TEXT, "theautomatedtester")
    test_link.click()
    time.sleep(1)
    driver.back()
    try:
        text_field.clear()
        time.sleep(2)
    except Exception as e:
        print(str(e))
        if str(e).__contains__("stale element reference"):
            return True
        else:
            return False
    else:
        print("No error encounter, stale_element test passed ")
    finally:
        print("stale_element test completed")


def stale_element_exception_handling(driver):
    ''' to avoid stale element reference exception, here element not stored in web-element obj
    instead directly used driver reference to locate element and send_keys() method '''

    driver.find_element(By.ID, "ta1").send_keys("Hello Universe !!")
    time.sleep(1)
    test_link = driver.find_element(By.LINK_TEXT, "theautomatedtester")
    test_link.click()
    time.sleep(1)
    driver.back()
    try:
        driver.find_element(By.ID, "ta1").clear()
        time.sleep(2)
    except Exception as e:
        print(str(e))
        if str(e).__contains__("stale element reference"):
            assert True
        else:
            assert False
        return False
    else:
        print("No error encounter, stale_element test passed ")
        return True
    finally:
        print("stale_element test completed")
