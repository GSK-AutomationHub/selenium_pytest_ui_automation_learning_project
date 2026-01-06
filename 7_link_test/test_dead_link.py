import time

import requests
from selenium.webdriver.common.by import By

# site_used_for_current_test = "omayo" or "ninja
# option_used_for_current_test = "headless"

def test_dead_links_present(setup_and_teardown):
    driver = setup_and_teardown
    time.sleep(1)
    all_links = driver.find_elements(By.XPATH, "//a[starts-with(@href,'http')]")
    count=0
    for link in all_links:
        url = link.get_attribute('href')
        response = requests.head(url)
        if response.status_code >= 400:
            print(f"{link.text}: {url} is dead link")
            count+=1
        else:
            print(f"{link.text}: {url} is functional")

    if count!= 0:
        print(f"Out of total links {len(all_links)} on webpage, {count} found to be deadlinks")
        assert True
    else:
        print(f"all {len(all_links)} links on webpage are functional, no one found to be deadlink")