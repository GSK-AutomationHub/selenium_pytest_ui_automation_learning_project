import time
from datetime import date
from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "none"
# option_used_for_current_test = "no"

def test_calender_input(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
    date_field = driver.find_element(By.ID,"datepicker")
    date_field.click()
    calender_drop_list = wait_for_visibility_of_element(driver, (By.ID, "ui-datepicker-div"))
    if calender_drop_list.is_displayed():
        select_date(driver,"June","2024",24)
        time.sleep(1)
    set_date = driver.execute_script("return document.getElementById('datepicker').value")
    assert set_date.__contains__("06/24/2024")



def test_calender_input_using_javascript(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
    driver.execute_script("document.getElementById('datepicker').value='06/24/2026'")
    time.sleep(2)
    set_date = driver.execute_script("return document.getElementById('datepicker').value")
    assert set_date.__contains__("06/24/2026")

def test_calender_input_using_send_keys(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
    date_field = driver.find_element(By.ID, "datepicker")
    date_field.send_keys("06/24/2026")
    time.sleep(2)
    set_date = driver.execute_script("return document.getElementById('datepicker').value")
    assert set_date.__contains__("06/24/2026")

def select_date(driver,month,year,day):
    current_date = date.today().strftime('%Y-%b-%d')
    user_date = year+'-'+month+'-'+str(day)
    if current_date > user_date:
        select_past_date(driver,month,year,day)
    else:
        select_future_date(driver,month,year,day)


def select_past_date(driver,month,year,day):
    calendar_current_month = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-month").text
    calendar_current_year = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-year").text
    while not (calendar_current_month.__eq__(month) and calendar_current_year.__eq__(year)):
        driver.find_element(By.CSS_SELECTOR, "span.ui-icon.ui-icon-circle-triangle-w").click()
        calendar_current_month = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-month").text
        calendar_current_year = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-year").text
    driver.find_element(By.XPATH, "(//a[@class='ui-state-default'])[" + str(day) + "]").click()
    time.sleep(1)

def select_future_date(driver,month,year,day):
    calendar_current_month = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-month").text
    calendar_current_year = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-year").text
    while not (calendar_current_month.__eq__(month) and calendar_current_year.__eq__(year)):
        driver.find_element(By.CSS_SELECTOR, "span.ui-icon.ui-icon-circle-triangle-e").click()
        calendar_current_month = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-month").text
        calendar_current_year = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-year").text
    driver.find_element(By.XPATH, "(//a[@class='ui-state-default'])[" + str(day) + "]").click()
    time.sleep(1)