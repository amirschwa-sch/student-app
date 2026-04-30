import time

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver



def test_open_students_page(driver):
    driver.get("http://127.0.0.1:5000")

    time.sleep(10)


    assert "127.0.0.1" in driver.current_url

def test_students_table_is_displayed(driver):
    driver.get("http://127.0.0.1:5000")

    table = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "table"))
    )

    assert table.is_displayed()
    time.sleep(5)



def test_students_table_has_data(driver):
    driver.get("http://127.0.0.1:5000")

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(By.TAG_NAME, "tr")) > 1
    )

    rows = driver.find_elements(By.TAG_NAME, "tr")
    assert len(rows) > 1  # לפחות שורה אחת של נתונים

    time.sleep(5)


def test_add_student_updates_ui(driver):
    driver.get("http://127.0.0.1:5000")

    name_input = driver.find_element(By.ID, "nameBox")
    age_input = driver.find_element(By.ID, "ageBox")
    add_button = driver.find_element(By.ID, "btAdd")

    name_input.send_keys("QA Test")
    age_input.send_keys("25")
    add_button.click()

    # מחכים שהתלמיד יופיע בטבלה
    WebDriverWait(driver, 10).until(
        lambda d: "QA Test" in d.page_source
    )

    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")


    assert any("QA Test" in row.text for row in rows)



def test_delete_QA_test(driver):
    driver.get("http://127.0.0.1:5000")

    time.sleep(2)

    #  מוצאים את השורה של QA Test
    rows = driver.find_elements(By.TAG_NAME, "tr")

    student_id = None
    for row in rows:
        if "QA Test" in row.text:
            student_id = row.find_elements(By.TAG_NAME, "td")[0].text
            break

    assert student_id is not None

    # מוחקים
    driver.find_element(By.ID, "idBox").send_keys(student_id)
    driver.find_element(By.ID, "btDelete").click()

    alert = driver.switch_to.alert
    alert.accept()

    time.sleep(2)

    #  בדיקה שהוא נעלם
    assert "QA Test" not in driver.page_source


def test_update_student_5_age(driver):
    driver.get("http://127.0.0.1:5000")

    driver.find_element(By.ID, "idBox").send_keys("5")

    driver.find_element(By.ID, "nameBox").send_keys("Test User")

    age_input = driver.find_element(By.ID, "ageBox")
    age_input.send_keys("55")

    driver.find_element(By.ID, "btUpdate").click()

    alert = driver.switch_to.alert
    alert.accept()

    time.sleep(2)

    assert "35" in driver.page_source