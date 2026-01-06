from selenium.webdriver import Keys

# site_used_for_current_test = "https://omayo.blogspot.com/"
# option_used_for_current_test = "no"

def test_app_command(setup_and_teardown):
    driver = setup_and_teardown
    print(driver.title)
    print(driver.current_url)
    if driver.title.__contains__("omayo") and driver.current_url.__contains__("omayo"):
        assert True
    else:
        assert False
    driver.switch_to.new_window("tab")
    driver.set_page_load_timeout(3)
    driver.get("https://tutorialsninja.com/demo/")
    print(driver.title)
    print(driver.current_url)
    if driver.title.__contains__("Store") and driver.current_url.__contains__("ninja"):
        assert True
    else:
        assert False
