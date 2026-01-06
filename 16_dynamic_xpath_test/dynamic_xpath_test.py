from selenium.webdriver.common.by import By

# site_used_for_current_test = "omayo"
# option_used_for_current_test = "no"

def test_dynamic_xpath(setup_and_teardown):
    driver = setup_and_teardown
    count = 0
    for i in range(1,6):
        driver.find_element(By.XPATH,"(//div[@id='LinkList1']//a)["+str(i)+"]").click()
        print(driver.title)
        driver.back()
        count+=1

    assert count == 5