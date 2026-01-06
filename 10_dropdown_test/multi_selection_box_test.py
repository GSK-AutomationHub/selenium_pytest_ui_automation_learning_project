import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# site_used_for_current_test = "https://omayo.blogspot.com/"
# OR site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

multi_option =None

def test_multi_selection_box(setup_and_teardown):
    driver = setup_and_teardown
    multi_selection_box = driver.find_element(By.ID,"multiselect1")
    multi_option = Select(multi_selection_box)
    volvo_option = driver.find_element(By.XPATH, "//option[@value='volvox']")
    assert check_if_element_is_multiple_box(multi_option)
    assert select_by_visible_text_value_index(multi_option)
    assert deselect_by_visible_text_value_index(multi_option,volvo_option)
    assert select_all_options(multi_option)
    assert deselect_all_options(multi_option,volvo_option)


def check_if_element_is_multiple_box(multi_option):
    if multi_option.is_multiple:
        print("this is multiple selection box")
        return True
    else:
        print("this is not multiple selection box")
        return False


def select_by_visible_text_value_index(multi_option):
    multi_option.select_by_visible_text("Volvo")
    multi_option.select_by_value("Hyundaix")
    multi_option.select_by_index(2)
    time.sleep(3)
    print(multi_option.all_selected_options)
    return multi_option.first_selected_option.text.__contains__("Volvo")



def deselect_by_visible_text_value_index(multi_option,volvo_option):
     multi_option.deselect_by_visible_text("Volvo")
     multi_option.deselect_by_value("Hyundaix")
     multi_option.deselect_by_index(2)
     time.sleep(3)
     if not volvo_option.is_selected():
         return True
     else:
         return False


def select_all_options(multi_option):
    option_list = multi_option.options
    for option in option_list:
        print(option.text)
        option.click()
    time.sleep(3)
    return multi_option.first_selected_option.text.__contains__("Volvo")

def deselect_all_options(multi_option,volvo_option):
    option_list = multi_option.options
    for option in option_list:
        print(option.text)
        option.click()
    time.sleep(3)
    if not volvo_option.is_selected():
        return True
    else:
        return False