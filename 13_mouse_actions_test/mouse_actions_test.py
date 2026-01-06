import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from utilities.sync_utility import wait_for_visibility_of_element

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_mouse_actions(setup_and_teardown):
    driver = setup_and_teardown
    action = ActionChains(driver)
    # assert verify_element_hover(driver,action)
    # assert verify_drag_and_drop(driver, action)
    # assert verify_click_hold_and_release(driver, action)
    # assert verify_drag_and_drop_with_offset(driver, action, 15)
    # assert verify_send_keys(driver,action)
    # assert verify_press_hold_release_key(driver, action)
    # assert verify_resizing_element(driver, action)
    # assert verify_left_click(driver,action)
    # assert verify_double_click(driver,action)
    # assert verify_right_click(driver,action)
    assert verify_form_submission(driver, action)



def verify_element_hover(driver,action):
    driver.get("https://practice-automation.com/hover/")
    mouse_over_menu = driver.find_element(By.ID,"mouse_over")
    action.move_to_element(mouse_over_menu).perform()
    print(mouse_over_menu.text)
    return mouse_over_menu.text.__contains__("You did it!")


def verify_drag_and_drop(driver,action):
    driver.get("https://practice-automation.com/gestures/")
    drag_drop_section = driver.find_element(By.XPATH,"//p[contains(text(),'Drag and drop')]")
    driver.execute_script("arguments[0].scrollIntoView(true);",drag_drop_section)
    source = driver.find_element(By.ID, "dragMe")
    target = driver.find_element(By.ID, "div2")
    action.drag_and_drop(source,target).perform()
    dragged_img = driver.find_element(By.XPATH,"//div[@id='div2']/img")
    return dragged_img.is_displayed()


def verify_click_hold_and_release(driver,action):
    driver.get("http://www.dhtmlgoodies.com/scripts/drag-drop-custom/demo-drag-drop-3.html#google_vignette")
    madrid = driver.find_element(By.ID,"box7")
    spain = driver.find_element(By.ID,"box107")
    action.click_and_hold(madrid).move_to_element(spain).release().perform()
    dragged_img = driver.find_element(By.CSS_SELECTOR,"div#box107")
    return dragged_img.is_displayed()


def verify_drag_and_drop_with_offset(driver,action,slide_by_value):
    driver.get("https://omayo.blogspot.com/p/page3.html")
    min_price_slider_option = driver.find_element(By.XPATH,"//a[@aria-labelledby='price-min-label']")
    max_price_slider_option = driver.find_element(By.XPATH, "//a[@aria-labelledby='price-max-label']")
    price_min_before_slide = min_price_slider_option.get_attribute("title")
    price_max_before_slide = max_price_slider_option.get_attribute("title")
    print("before slider action",price_min_before_slide)
    print("before slider action", price_max_before_slide)
    try:
        action.drag_and_drop_by_offset(min_price_slider_option,-slide_by_value,0).perform()
        action.drag_and_drop_by_offset(max_price_slider_option,slide_by_value,0).perform()
        time.sleep(2)
    except Exception as e:
        print(str(e))
    else:
        price_min_after_slide = min_price_slider_option.get_attribute("title")
        price_max_after_slide = max_price_slider_option.get_attribute("title")
        print("after slider action", price_min_after_slide)
        print("after slider action", price_max_after_slide)
        if ((int(price_min_before_slide) - int(price_min_after_slide) >= slide_by_value) and
                (int(price_max_after_slide) - int(price_max_before_slide) >=slide_by_value)):
            return True
        else:
            return False
    finally:
        print("drag_and_drop_with_offset test completed")


def verify_send_keys(driver,action):
    driver.get("https://tutorialsninja.com/demo/index.php?route=account/login")
    driver.find_element(By.ID,"input-email").send_keys("abc")
    driver.find_element(By.ID,"input-password").send_keys("abc")
    driver.find_element(By.ID,"input-password").submit()
    time.sleep(2)
    driver.find_element(By.ID,"input-email").clear()
    driver.find_element(By.ID,"input-email").send_keys("xyz")
    driver.find_element(By.ID,"input-password").send_keys("abc")
    driver.find_element(By.ID,"input-password").send_keys(Keys.ENTER)
    time.sleep(2)
    driver.find_element(By.ID,"input-email").clear()
    driver.find_element(By.ID,"input-email").send_keys("PQR")
    driver.find_element(By.ID,"input-password").send_keys("abc")
    action.send_keys(Keys.ENTER).perform()
    time.sleep(2)
    actual_error_msg = driver.find_element(By.CSS_SELECTOR, "div.alert.alert-danger.alert-dismissible").text
    print(actual_error_msg)
    expected_error_msg = "Warning: No match for E-Mail Address and/or Password"
    return actual_error_msg.__contains__(expected_error_msg)


def verify_press_hold_release_key(driver, action):
    driver.get("https://omayo.blogspot.com/")
    parent = driver.current_window_handle
    links = driver.find_elements(By.XPATH,"//div[@id='LinkList1']//a")
    for link in links:
        action.key_down(Keys.CONTROL).click(link).key_up(Keys.CONTROL).perform()
    windows = driver.window_handles
    print(len(windows))
    count = 0
    for i in range(len(windows)):
        if windows[i] != parent or driver.title != "omayo (QAFox.com)":
            driver.switch_to.window(windows[i])
            time.sleep(2)
            print(driver.title)
            driver.close()
            count += 1
    return count == len(links)


def verify_left_click(driver,action):
    driver.get("https://practice-automation.com/broken-links/")
    broken_link= driver.find_element(By.LINK_TEXT,"broken link")
    #clk = Keys.CONTROL + Keys.ENTER
    action.click(broken_link).perform()
    return driver.title.__contains__("Page not found")


def verify_double_click(driver,action):
    driver.get("https://omayo.blogspot.com/")
    double_click_btn = driver.find_element(By.ID,"testdoubleclick")
    driver.execute_script("arguments[0].scrollIntoView(true);",double_click_btn)
    time.sleep(1)
    action.double_click(double_click_btn).perform()
    drop_list = wait_for_visibility_of_element(driver,(By.ID,"myDropdown"))
    time.sleep(1)
    return drop_list.is_displayed()

def verify_right_click(driver,action):
    driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
    right_click_me_btn = driver.find_element(By.CSS_SELECTOR,"span.context-menu-one")
    action.context_click(right_click_me_btn).perform()
    menu_list = wait_for_visibility_of_element(driver,(By.CSS_SELECTOR,"ul.context-menu-root"))
    return menu_list.is_displayed()


def verify_resizing_element(driver,action):
    driver.get("https://jqueryui.com/resizable/")
    demo_frame = driver.find_element(By.CSS_SELECTOR,"iframe.demo-frame")
    driver.switch_to.frame(demo_frame)
    resizable_handle = driver.find_element(By.CSS_SELECTOR,"div.ui-resizable-handle.ui-resizable-se.ui-icon.ui-icon-gripsmall-diagonal-se")
    size_info_before_resize = resizable_handle.location
    # action.drag_and_drop_by_offset(resizable_handle,50,50).perform()
    action.click_and_hold(resizable_handle).move_to_element_with_offset(resizable_handle,30,60).release().perform()
    time.sleep(3)
    size_info_after_resize = resizable_handle.location
    if size_info_before_resize != size_info_after_resize:
        print(f"element size before resizing -  {size_info_before_resize}")
        print(f"element size after resizing -  {size_info_after_resize}")
        return True
    else:
        return False


def verify_form_submission(driver, action):
    driver.get("https://tutorialsninja.com/demo/index.php?route=account/register")
    driver.find_element(By.ID,"input-firstname").send_keys("Bunny")
    action.send_keys(Keys.TAB).pause(2).send_keys("Jackson").send_keys(Keys.TAB).pause(2)\
     .send_keys("bunnyj@testmail.com").send_keys(Keys.TAB).pause(2).send_keys("1234567890")\
     .send_keys(Keys.TAB).pause(2).send_keys("bunnyj@123").send_keys(Keys.TAB).pause(2)\
     .send_keys("bunnyj@123").send_keys(Keys.TAB).send_keys(Keys.TAB).send_keys(Keys.TAB)\
     .send_keys(Keys.SPACE).send_keys(Keys.ENTER).perform()
    time.sleep(2)
    account_created_msg = driver.find_element(By.XPATH,"//div[@id='content']/h1")
    return account_created_msg.is_displayed()

