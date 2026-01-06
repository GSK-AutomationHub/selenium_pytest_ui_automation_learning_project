import time

# site_used_for_current_test = "https://omayo.blogspot.com/"
# option_used_for_current_test = "no"

def test_browser_command(setup_and_teardown):
    driver = setup_and_teardown
    driver.minimize_window()
    time.sleep(1)
    driver.fullscreen_window()
    time.sleep(1)
    driver.set_window_size(600,600)
    time.sleep(1)
    size_info = driver.get_window_size()
    print(size_info)
    if size_info.get("width") == 600 and size_info.get("height") == 600:
        assert True
    else:
        assert False
    driver.maximize_window()
    time.sleep(1)
    driver.refresh()
    time.sleep(1)
    driver.switch_to.new_window("tab")
    driver.get("https://tutorialsninja.com/demo/")
    print(driver.title)
    if driver.title.__contains__("Store"):
        assert True
    else:
        assert False
    driver.get("https://omayo.blogspot.com/")
    time.sleep(1)
    print(driver.title)
    if driver.title.__contains__("omayo"):
        assert True
    else:
        assert False
    driver.back()
    print(driver.title)
    assert driver.title.__contains__("Store")
    driver.forward()
    print(driver.title)
    assert driver.title.__contains__("omayo")
    time.sleep(1)