import time

from selenium.webdriver.common.by import By

from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "https://practice-automation.com/modals/"
# OR site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_cookies_popup(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://www.cigniti.com/")
    cookies_popup = wait_for_visibility_of_element(driver,(By.XPATH,"//div[@aria-label='Cookie Consent Prompt']"))
    if cookies_popup.is_displayed():
        decline_btn = driver.find_element(By.XPATH,"//button[text()='Decline']")
        time.sleep(1)
        decline_btn.click()
        assert True
    else:
        print("there is no cookies popup present on webpage")
        assert False


