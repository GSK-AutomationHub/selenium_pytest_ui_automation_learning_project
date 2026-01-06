import time

from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "https://practice-automation.com/modals/"
# OR site_used_for_current_test = "modal"
# option_used_for_current_test = "no"

def test_bootstrap_modal(setup_and_teardown):
    driver = setup_and_teardown
    simple_modal_btn = driver.find_element(By.ID,"simpleModal")
    simple_modal_btn.click()
    simple_modal = wait_for_visibility_of_element(driver,(By.ID,"popmake-1318"))
    try:
        if simple_modal.is_displayed():
            simple_modal_heading = driver.find_element(By.ID,"pum_popup_title_1318")
            print(simple_modal_heading.text)
            simple_modal_content = driver.find_element(By.CSS_SELECTOR,"div#popmake-1318>div>p")
            print(simple_modal_content.text)
            simple_modal_close_btn = driver.find_element(By.XPATH,"(//button[@aria-label='Close'])[2]")
            simple_modal_close_btn.click()
            time.sleep(1)
        else:
            print("simple modal is not visible")
    except Exception as e:
        print(str(e))
    else:
        print("test_bootstrap_modal test passed")
    finally:
        print("test_bootstrap_modal test completed")