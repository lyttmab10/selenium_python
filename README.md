# Python Selenium + Pytest Tests

แปลงมาจาก Selenium + JUnit 5 (Java) เป็น Selenium + Pytest (Python)

## โครงสร้างโฟลเดอร์ที่แนะนำ

```
python_tests/
├── src/
│   └── bmi-calculator.html
├── test_bmi_calculator.py
├── test_google_search.py
└── requirements.txt
```

คัดลอกไฟล์ `bmi-calculator.html` ไปไว้ใน `python_tests/src/` (path เดียวกับที่ใช้ใน Java เดิม)

## ติดตั้ง dependency

```
pip install -r requirements.txt
```

(ถ้าใช้ Selenium 4.6 ขึ้นไป ไม่ต้องดาวน์โหลด/ระบุ path ของ chromedriver เอง — Selenium Manager
จะจัดการให้อัตโนมัติ ตรงกับที่ทำใน Java เดิม)

## รันเทส

```
pytest -v
```

รันเสร็จแล้วจะได้ **รายงานผลการทดสอบ** เป็นไฟล์ HTML ไฟล์เดียว (เปิดดูง่าย ไม่ต้องเชื่อมต่อเน็ต) อยู่ที่:

```
reports/report.html
```

เปิดไฟล์นี้ด้วย browser เพื่อดูสรุปผล เช่น จำนวน test ที่ผ่าน/ไม่ผ่าน, เวลาที่ใช้รันแต่ละเคส,
และ log/หมายเหตุของแต่ละ test ถ้า test ไหน **fail** ระบบจะแคป **ภาพหน้าจอ ณ ตอนที่ fail**
พร้อมแนบ URL ปัจจุบันของหน้าเว็บไว้ในรายงานให้อัตโนมัติ (เก็บไว้ที่ `reports/screenshots/`)

ถ้าต้องการตั้งชื่อรายงานแยกตามรอบที่รัน (ไม่ให้ทับไฟล์เดิม) รันแบบนี้แทน:

```
pytest --html=reports/report_$(date +%Y%m%d_%H%M%S).html --self-contained-html
```

## หมายเหตุการแปลงจาก Java

| Java (JUnit 5)                     | Python (Pytest)                          |
|-------------------------------------|-------------------------------------------|
| `@BeforeEach` / `@AfterEach`        | `@pytest.fixture` (setup ก่อน `yield`, teardown หลัง `yield`) |
| `@Test`                             | ฟังก์ชันที่ขึ้นต้นด้วย `test_`             |
| `@Disabled("...")`                  | `@pytest.mark.skip(reason="...")`         |
| `assertTrue(x, msg)`                | `assert x, msg`                           |
| `WebDriverWait` + `ExpectedConditions` | `WebDriverWait` + `expected_conditions` (`EC`) |
| `System.setProperty("webdriver.chrome.driver", ...)` | `Service(executable_path=...)` ส่งเข้า `webdriver.Chrome(service=service)` |

ไฟล์ `chromedriver.exe` ที่แนบมาไม่จำเป็นต้องใช้แล้วถ้าใช้ Selenium 4.6+ (Selenium Manager จัดการให้)
แต่ถ้าต้องการระบุ path เอง มีคอมเมนต์ตัวอย่างไว้ให้ใน `test_google_search.py`

## การรายงานผล (Reporting)

ใช้ปลั๊กอิน `pytest-html` (ตั้งค่าไว้แล้วใน `pytest.ini` ด้วย `addopts`) เพื่อสร้างรายงานอัตโนมัติทุกครั้งที่รัน `pytest`
`conftest.py` เพิ่ม hook สำหรับ:
- สร้างโฟลเดอร์ `reports/` และ `reports/screenshots/` อัตโนมัติ
- ตั้งชื่อหัวข้อรายงาน
- แคปภาพหน้าจอ + แนบ URL ปัจจุบันลงในรายงาน เฉพาะตอนที่ test fail (ช่วยดีบักได้เร็วขึ้นโดยไม่ต้องรันซ้ำ)
