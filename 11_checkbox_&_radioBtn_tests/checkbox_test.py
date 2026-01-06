
import time
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_checkbox_selection(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://testautomationpractice.blogspot.com/")
    # selectCheckbox1(driver, 'monday')
    # selectCheckbox2(driver, 'friday')
    # time.sleep(2)
    selectStartIndexBaseCheckboxes(driver, 2)
    selectLastIndexBaseCheckboxes(driver,1)
    time.sleep(2)
    selectAllCheckboxes(driver)



def selectCheckbox1(driver,day):
    checkbox = (driver.find_element(By.XPATH, "//input[@class='form-check-input' and @id='" + day + "']"))
    if checkbox.is_selected():
        pass
    else:
        checkbox.click()
    print("The checkbox " + day + "  selected, True or false?", checkbox.is_selected())

 # handling case sensetive string in python --> lower(), upper(0, casefold(), re.search()
        # if checkbox.get_attribute('value') == day.lower():
        # if re.search(day,checkbox_value,re.IGNORECASE)
        # if day.casefold() == checkbox.get_attribute('value').casefold():

def selectCheckbox2(driver,day):
    checkboxes = driver.find_elements(By.XPATH, "//input[@class='form-check-input' and @type='checkbox']")
    for checkbox in checkboxes:
       if checkbox.get_attribute('value') == day and (not checkbox.is_selected()):
           checkbox.click()

def selectAllCheckboxes(driver):
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for checkbox in checkboxes:
        if not checkbox.is_selected():
            checkbox.click()
        else:
            pass

def selectLastIndexBaseCheckboxes(driver,no):
    # select last 3 checkboxes
    # formula -> len(CB) - desired checkbox count = starting index in for range
    # so its --> 7 -3 = 5
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for i in range(len(checkboxes)-no,len(checkboxes)):
        if not checkboxes[i].is_selected():
            checkboxes[i].click()
        else:
            pass


def selectStartIndexBaseCheckboxes(driver,no):
    # select first 3 checkboxes
    # formula -> in for range apply filter if i < 3 (or count/no of desired checkboxes)
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for i in range(len(checkboxes)):
        if i < no and (not checkboxes[i].is_selected()):
            checkboxes[i].click()
        else:
            pass



