import time

from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_frames(setup_and_teardown):
    driver = setup_and_teardown
    #iframe_selection_with_id(driver)
    #iframe_selection_with_name(driver)
    frame_selection_with_web_element(driver)

def iframe_selection_with_id(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")
    time.sleep(2)
    popup = driver.find_element(By.XPATH,"//div[@role='alert']")
    if popup.is_displayed():
        popup_close_btn = driver.find_element(By.CSS_SELECTOR,"button.tox-notification__dismiss")
        popup_close_btn.click()
    time.sleep(2)
    driver.switch_to.frame("mce_0_ifr")
    time.sleep(2)
    content = driver.find_element(By.XPATH,"//body[@id='tinymce']/p")
    print(content.text)
    assert content.text.__contains__("content goes here")

def iframe_selection_with_name(driver):
    driver.get("https://demo.automationtesting.in/Frames.html")
    time.sleep(1)
    driver.switch_to.frame("SingleFrame")
    text_field = driver.find_element(By.XPATH,"//input[@type='text']")
    driver.execute_script("arguments[0].scrollIntoView(true);",text_field)
    text_field.send_keys("Hello Universe !!!")
    time.sleep(1)
    assert text_field.get_property("value").__contains__("Hello Universe !!!")

def frame_selection_with_web_element(driver):
    driver.get("https://docs.oracle.com/javase/8/docs/api/")
    frame_element = driver.find_element(By.XPATH,"//frame[contains(@title,'interface descriptions')]")
    driver.switch_to.frame(frame_element)
    descriptions_link = driver.find_element(By.LINK_TEXT,"Description")
    descriptions_link.click()
    footer_overview_menu = driver.find_element(By.XPATH,"(//li[@class='navBarCell1Rev'])[2]")
    assert footer_overview_menu.is_displayed()
    #driver.execute_script("arguments[0].scrollIntoView(true);",descriptions_link)
    driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
    assert descriptions_link.is_displayed()