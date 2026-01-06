from selenium.webdriver.common.by import By


# site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

def test_web_table(setup_and_teardown):
    driver = setup_and_teardown
    web_table = driver.find_element(By.ID,"table1")
    table_columns = get_table_columns(driver)
    table_rows = get_table_rows(driver)
    print(f"web table total rows are {len(table_rows)} and total columns are {len(table_columns)}")
    for r in range (len(table_rows)):
        for c in range (1,len(table_columns)+1):
            if r == 0:
               print(driver.find_element(By.XPATH,"//table[@id='table1']//th["+str(c)+"]").text,end=' ')
            else:
                print(driver.find_element(By.XPATH,"//table[@id='table1']/tbody/tr["+str(r)+"]/td["+str(c)+"]").text,end=' ')
        print()

def get_table_rows(driver):
    table_rows = driver.find_elements(By.XPATH,"//table[@id='table1']//tr")
    return table_rows

def get_table_columns(driver):
    table_columns = driver.find_elements(By.XPATH,"//table[@id='table1']//th") # or //table[@id='table1']/thead/tr/th
    return table_columns