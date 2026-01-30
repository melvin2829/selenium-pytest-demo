
def test_valid_login(driver):
    driver.find_element("id", "username").send_keys("user")
    driver.find_element("id", "password").send_keys("pass")
    driver.find_element("id", "login").click()
    assert driver.title == "Dashboard"
