import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    # ทำงานก่อนเริ่มทุกๆ Test Case: เปิด Browser และไปที่ไฟล์ bmi-calculator.html ในเครื่อง
    # ไม่ต้องระบุ path ของ chromedriver เอง เพราะ Selenium Manager (built-in ตั้งแต่ Selenium 4.6+)
    # จะดาวน์โหลดและจัดการ driver เวอร์ชันที่ตรงกับ Chrome ในเครื่องให้อัตโนมัติ
    drv = webdriver.Chrome()

    html_path = os.path.join(os.path.dirname(__file__), "src", "bmi-calculator.html")
    file_url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    drv.get(file_url)

    yield drv

    # ทำงานหลังจบทุกๆ Test Case: ปิด Browser และคืนทรัพยากรระบบทั้งหมด
    drv.quit()


def test_tc_201_calculate_bmi_metric_units_normal_result(driver):
    wait = WebDriverWait(driver, 10)

    # 1. คลิกแท็บ Metric Units
    metric_tab = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[@data-unit='metric']"))
    )
    metric_tab.click()

    # 2. กรอก Age
    age_input = wait.until(EC.visibility_of_element_located((By.ID, "cage")))
    age_input.clear()
    age_input.send_keys("25")

    # 3. เลือก Gender = Male
    male_radio = driver.find_element(By.ID, "genderMale")
    if not male_radio.is_selected():
        male_radio.click()

    # 4. กรอก Height (cm)
    height_input = driver.find_element(By.ID, "cheightmeter")
    height_input.clear()
    height_input.send_keys("180")

    # 5. กรอก Weight (kg)
    weight_input = driver.find_element(By.ID, "ckg")
    weight_input.clear()
    weight_input.send_keys("65")

    # 6. คลิกปุ่ม Calculate
    calculate_btn = driver.find_element(By.ID, "calculateBtn")
    calculate_btn.click()

    # 7. รอผลลัพธ์แสดงและตรวจสอบค่า BMI
    result_panel = wait.until(EC.visibility_of_element_located((By.ID, "bmiresult")))
    result_text = result_panel.text

    print("Result:", result_text)

    assert "20.1" in result_text, "ค่า BMI ควรเป็น 20.1 kg/m2"
    assert "Normal" in result_text, "ผลลัพธ์ควรระบุว่าอยู่ในเกณฑ์ Normal"
