import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"


def test_JQuery_dropdown(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://www.jqueryscript.net/demo/Drop-Down-Combo-Tree/")
    single_option_selection(driver,"choice 2 3")
    multi_option_selection(driver, ['choice 2 3','choice 5','choice 6 2 3'])

def multi_option_selection(driver,option_choice):
    multi_selection_dropdown = driver.find_element(By.ID, "justAnInputBox")
    multi_selection_dropdown.click()
    for i in range (len(option_choice)):
        checkbox = driver.find_element(By.XPATH,"(//span[contains(text(),'"+option_choice[i]+"')])[1]")
        checkbox.click()
        time.sleep(1)
    selected_option = multi_selection_dropdown.get_property("value")
    selected_option = selected_option.split(',')
    selected_option = [string.strip() for string in selected_option]     #' '.join(string.split())
    print(type(selected_option),selected_option, option_choice)
    assert selected_option == option_choice

def single_option_selection(driver,option_choice):
    single_selection_dropdown = driver.find_element(By.ID, "justAnotherInputBox")
    single_selection_dropdown.click()
    single_selection_dropdown.send_keys(option_choice)
    time.sleep(2)
    single_selection_dropdown.click()
    selected_option = single_selection_dropdown.get_property("value")
    assert selected_option == option_choice
