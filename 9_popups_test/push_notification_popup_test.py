import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "https://the-internet.herokuapp.com/geolocation"
# OR site_used_for_current_test = "location"
# option_used_for_current_test = "no"


def test_web_push_notifications(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(2)
    btn = driver.find_element(By.XPATH,"//button[text()='Where am I?']")
    btn.click()
    time.sleep(2)