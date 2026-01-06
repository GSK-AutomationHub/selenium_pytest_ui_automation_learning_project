import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# site_used_for_current_test = "https://omayo.blogspot.com/"
# OR site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

def test_dropdown(setup_and_teardown):
    driver = setup_and_teardown
    drop_down_field = driver.find_element(By.ID,"drop1")
    drop_list = Select(drop_down_field)
    if drop_list.is_multiple:
        print("this is multiple selection box")
    else:
        print("this is dropdown box")
    print(drop_list.first_selected_option)
    assert drop_list.first_selected_option.text.__contains__("Newsletters")
    drop_list.select_by_visible_text("doc 2")
    time.sleep(2)
    assert drop_list.first_selected_option.text.__contains__("doc 2")
    drop_list.select_by_value("jkl")
    time.sleep(2)
    assert drop_list.first_selected_option.text.__contains__("doc 3")
    drop_list.select_by_index(4)
    time.sleep(2)
    assert drop_list.first_selected_option.text.__contains__("doc 4")

    drop_list_options = drop_list.options
    print(len(drop_list_options))
    for option in drop_list_options:
        print(option.text)
        print(option.get_attribute('value'))
