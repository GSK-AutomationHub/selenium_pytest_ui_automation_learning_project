import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"


def test_auto_suggestive_dropdown(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://www.makemytrip.com/")
    login_modal_close_btn = wait_for_visibility_of_element(driver, (By.CSS_SELECTOR, "span.commonModal__close"))
    if login_modal_close_btn.is_displayed():
        login_modal_close_btn.click()
    else:
        print("Login modal not displayed")
    time.sleep(1)
    assert select_from_city(driver,"PNQ","pune")
    assert select_to_city(driver, "GOI","goa")


def select_from_city(driver, search_criteria,desired_city):
    driver.find_element(By.ID,"fromCity").click()
    from_text_field = driver.find_element(By.XPATH, "//input[@placeholder='From']")
    from_text_field.send_keys(search_criteria)
    time.sleep(2)
    auto_suggestion_city_codes = driver.find_elements(By.CSS_SELECTOR, "div.font14.lightGreyText.latoBold")
    for code in auto_suggestion_city_codes:
        if code.text == search_criteria:
            code.click()
            selection = driver.find_element(By.CSS_SELECTOR,"input#fromCity").get_property('value')
            if selection.__contains__(desired_city.title()):
                print(f"boarding city set to {desired_city.title()}")
                return True
            else:
                return False


def select_to_city(driver, search_criteria,desired_city):
    driver.find_element(By.ID,"toCity").click()
    from_text_field = driver.find_element(By.XPATH, "//input[@placeholder='To']")
    from_text_field.send_keys(search_criteria)
    time.sleep(2)
    auto_suggestion_city_codes = driver.find_elements(By.CSS_SELECTOR,"div.font14.lightGreyText.latoBold")
    for code in auto_suggestion_city_codes:
        if code.text == search_criteria:
            code.click()
            selection = driver.find_element(By.CSS_SELECTOR,"input#toCity").get_property('value')
            if selection.__contains__(desired_city.title()):
                print(f"destination city set to {desired_city.title()}")
                return True
            else:
                return False

