from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. เปิด Browser (ใช้ Chrome หรือเปลี่ยนเป็น webdriver.Firefox() ตามต้องการ)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

# 2. เปิดหน้าเว็บ
driver.get("https://www.calculator.net/bmi-calculator.html")

# 3. สคริปต์การทำงาน
driver.find_element(By.XPATH, "//table[@id='calinputtable']/tbody/tr").click()

driver.find_element(By.ID, "cage").clear()
driver.find_element(By.ID, "cage").send_keys("42")

driver.find_element(By.XPATH, "//table[@id='metricheightweight']/tbody/tr").click()

driver.find_element(By.ID, "cheightmeter").clear()
driver.find_element(By.ID, "cheightmeter").send_keys("120")

driver.find_element(By.XPATH, "//body").click()

driver.find_element(By.XPATH, "//div[@id='content']/div[4]/div[2]").click()

driver.find_element(By.ID, "cheightmeter").clear()
driver.find_element(By.ID, "cheightmeter").send_keys("250")

driver.find_element(By.XPATH, "//body").click()

driver.find_element(By.ID, "ckg").clear()
driver.find_element(By.ID, "ckg").send_keys("100")

driver.find_element(By.ID, "content").click()

# หน่วงเวลา 5 วินาทีเพื่อดูผลลัพธ์
time.sleep(5)

# ปิด Browser เมื่อทำงานเสร็จ (หากต้องการให้ปิดอัตโนมัติ ให้ลบ # ออก)
# driver.quit()