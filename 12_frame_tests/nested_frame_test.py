import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_nested_frame(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://letcode.in/frame/")
    driver.switch_to.frame("firstFr")
    print("In Parent Frame")
    driver.find_element(By.NAME,"fname").send_keys("Virat")
    driver.find_element(By.NAME,"lname").send_keys("Kohli")
    time.sleep(1)
    child_frame = driver.find_element(By.XPATH,"//iframe[@src='innerframe']")
    driver.switch_to.frame(child_frame)
    print("In Child Frame")
    driver.find_element(By.NAME, "email").send_keys("virukohli@dedanadan.com")
    time.sleep(1)
    driver.find_element(By.NAME, "email").clear()
    time.sleep(1)
    driver.switch_to.parent_frame()
    print("Switched Back to Parent Frame")
    driver.find_element(By.NAME, "fname").clear()
    driver.find_element(By.NAME, "lname").clear()
    time.sleep(1)
    driver.switch_to.default_content()
    print("Navigated to main Webpage")
    frame_heading = driver.find_element(By.CSS_SELECTOR,"div.container>h1")
    print("page title is- ",frame_heading.text)
    assert frame_heading.is_displayed() and frame_heading.text.__eq__("Frame")
    action = ActionChains(driver)
    