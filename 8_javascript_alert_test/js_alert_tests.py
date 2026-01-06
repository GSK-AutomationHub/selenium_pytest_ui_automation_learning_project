import time
import pytest
from selenium.webdriver.common.by import By

# site_used_for_current_test = "https://the-internet.herokuapp.com/javascript_alerts"
# OR site_used_for_current_test = "alert"
# option_used_for_current_test = "no"

def test_js_info_alert(setup_and_teardown):
    driver = setup_and_teardown
    info_alert_btn = driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']")
    info_alert_btn.click()
    time.sleep(2)
    info_alert = driver.switch_to.alert
    print(info_alert.text)
    assert info_alert.text.__contains__("I am a JS Alert")
    info_alert.accept()
    result_text = driver.find_element(By.XPATH, "//p[@id='result']")
    print(result_text.text)
    assert result_text.text.__contains__("successfully clicked an alert")
    info_alert_btn.click()
    time.sleep(2)
    info_alert.dismiss()
    print(result_text.text)
    assert result_text.text.__contains__("successfully clicked an alert")


def test_js_confirmation_alert(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(1)
    confirmation_alert_btn = driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']")
    confirmation_alert_btn.click()
    time.sleep(2)
    confirmation_alert = driver.switch_to.alert
    print(confirmation_alert.text)
    assert confirmation_alert.text.__contains__("I am a JS Confirm")
    confirmation_alert.accept()
    result_text = driver.find_element(By.XPATH, "//p[@id='result']")
    print(result_text.text)
    assert result_text.text.__contains__("clicked: Ok")
    confirmation_alert_btn.click()
    time.sleep(2)
    confirmation_alert.dismiss()
    print(result_text.text)
    assert result_text.text.__contains__("clicked: Cancel")


def test_js_prompt_alert(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(1)
    prompt_alert_btn = driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']")
    prompt_alert_btn.click()
    time.sleep(2)
    prompt_alert = driver.switch_to.alert
    print(prompt_alert.text)
    assert prompt_alert.text.__contains__("I am a JS prompt")
    prompt_alert.send_keys("Hello Universe !!")
    prompt_alert.accept()
    result_text = driver.find_element(By.XPATH, "//p[@id='result']")
    print(result_text.text)
    assert result_text.text.__contains__("You entered: Hello Universe !!")
    prompt_alert_btn.click()
    time.sleep(2)
    prompt_alert.dismiss()
    print(result_text.text)
    assert result_text.text.__contains__("You entered: null")


def test_js_no_alert_exception(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(1)
    info_alert_btn = driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']")
    #info_alert_btn.click()
    try:
        info_alert = driver.switch_to.alert
        print(info_alert.text)
    except Exception as e:
        error_msg = str(e)
        if error_msg.__contains__("no such alert"):
            assert True
        else:
            assert False
    else:
        print("No exception observed during test ")
    finally:
        print("js no alert exception test completed")

@pytest.mark.thisone
def test_js_unexpected_alert_exception(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(1)
    info_alert_btn = driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']")
    info_alert_btn.click()
    time.sleep(2)
    try:
        prompt_alert_btn = driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']")
        prompt_alert_btn.click()
    except Exception as e:
        error_msg = str(e)
        if error_msg.__contains__("unexpected alert open"):
            assert True
        else:
            assert False
    else:
        print("No exception observed during test ")
    finally:
        print("js alert unexpected alert exception test completed")