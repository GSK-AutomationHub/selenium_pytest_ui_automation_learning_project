import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_bootstrap_dropdown(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://getbootstrap.com/docs/4.0/components/dropdowns/")
    dropdown = driver.find_element(By.ID,"dropdownMenuButton")
    dropdown.click()
    time.sleep(1)
    drop_list_optons = driver.find_elements(By.XPATH,"//button[@ID  ='dropdownMenuButton']//following-sibling::div/a")
    count=0
    for drop_list_option in drop_list_optons:
        print(drop_list_option.text)
        count+=1

    assert len(drop_list_optons) == count