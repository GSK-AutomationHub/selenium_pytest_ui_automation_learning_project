import time
from itertools import count

from selenium.webdriver.common.by import By

# site_used_for_current_test = "None"
# option_used_for_current_test = "no"

def test_sibling_frame(setup_and_teardown):
    driver = setup_and_teardown
    driver.get("https://the-internet.herokuapp.com/nested_frames")
    assert switch_to_top_frame(driver)
    driver.switch_to.default_content()
    assert switch_to_bottom_frame(driver)

def switch_to_top_frame(driver):
    driver.switch_to.frame("frame-top")
    print("In Top Parent Frame")
    count=0
    count+=1 if switch_to_top_left_frame(driver) else None
    driver.switch_to.parent_frame()
    count+=1 if switch_to_top_middle_frame(driver) else None
    driver.switch_to.parent_frame()
    count += 1 if switch_to_top_right_frame(driver) else None
    driver.switch_to.parent_frame()
    if count==3:
        return True
    else:
        return False


def switch_to_top_left_frame(driver):
    driver.switch_to.frame("frame-left")
    top_left_frame_content = driver.find_element(By.XPATH, "//body").text
    top_left_frame_content = top_left_frame_content.strip()
    print(f"top left frame content is- {top_left_frame_content}")
    return top_left_frame_content.__eq__("LEFT")

def switch_to_top_middle_frame(driver):
    driver.switch_to.frame("frame-middle")
    top_middle_frame_content = driver.find_element(By.XPATH, "//body").text
    top_middle_frame_content = top_middle_frame_content.strip()
    print(f"top middle frame content is- {top_middle_frame_content}")
    return top_middle_frame_content.__eq__("MIDDLE")

def switch_to_top_right_frame(driver):
    driver.switch_to.frame("frame-right")
    top_right_frame_content = driver.find_element(By.XPATH, "//body").text
    top_right_frame_content = top_right_frame_content.strip()
    print(f"top right frame content is- {top_right_frame_content}")
    return top_right_frame_content.__eq__("RIGHT")

def switch_to_bottom_frame(driver):
    driver.switch_to.frame("frame-bottom")
    print("In Bottom Frame")
    bottom_frame_content = driver.find_element(By.XPATH, "//body").text
    bottom_frame_content = bottom_frame_content.strip()
    print(f"top left frame content is- {bottom_frame_content}")
    return bottom_frame_content.__eq__("BOTTOM")