import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_radio_btn_selection(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://testautomationpractice.blogspot.com/")
    gender = 'male'
    radioBtn = driver.find_element(By.XPATH,"//input[@type='radio' and @id='"+gender+"']")
    if radioBtn.is_enabled() and not radioBtn.is_selected():
        radioBtn.click()
    print(gender+" radioBtn got selected True or false?", radioBtn.is_selected())
    time.sleep(2)
