
def test_search(driver):
    driver.find_element("id", "search").send_keys("phone")
    driver.find_element("id", "submit").click()
    driver.find_element("id", "result")
