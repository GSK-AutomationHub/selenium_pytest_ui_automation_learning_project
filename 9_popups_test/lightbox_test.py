import time

from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "https://tutorialsninja.com/demo/"
# OR site_used_for_current_test = "ninja"
# option_used_for_current_test = "no"

def test_light_box(setup_and_teardown):
    driver = setup_and_teardown
    search_text_field = driver.find_element(By.NAME,"search")
    search_text_field.send_keys("HP")
    search_btn = driver.find_element(By.CSS_SELECTOR,"span.input-group-btn>button")
    search_btn.click()
    time.sleep(1)
    search_result = driver.find_element(By.CSS_SELECTOR,"img[title='HP LP3065']")
    search_result.click()
    time.sleep(1)
    search_product_view = wait_for_visibility_of_element(driver,(By.XPATH,"(//img[@title='HP LP3065'])[1]"))
    search_product_view.click()
    time.sleep(1)
    hp_light_box = wait_for_visibility_of_element(driver,(By.CSS_SELECTOR,"img.mfp-img"))
    if hp_light_box.is_displayed():
        assert True
        hp_light_box_close_btn = driver.find_element(By.XPATH,"//button[@title='Close (Esc)']")
        hp_light_box_close_btn.click()
    else:
        assert False


