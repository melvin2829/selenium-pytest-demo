
def test_checkout(driver):
    driver.find_element("id", "checkout").click()
    assert False
