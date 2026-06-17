import unittest
# pyrefly: ignore [missing-import]
from selenium import webdriver
# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By
# pyrefly: ignore [missing-import]
from selenium.webdriver.support.ui import WebDriverWait
# pyrefly: ignore [missing-import]
from selenium.webdriver.support import expected_conditions as EC
# pyrefly: ignore [missing-import]
from selenium.webdriver.edge.service import Service
# pyrefly: ignore [missing-import]
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

class TestLoginScenarios(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))
        self.driver.maximize_window()

    def test_all_login_cases(self):
        driver = self.driver
        
        print("\nKIỂM THỬ: CÁC TÀI KHOẢN HỢP LỆ (ĐO LƯỜNG HIỆU SUẤT)")
        print(f"{'TÀI KHOẢN':<25} | {'TRẠNG THÁI':<10} | {'THỜI GIAN (PERF)':<20}")
        
        accounts = [
            "standard_user",
            "problem_user",
            "performance_glitch_user",
            "error_user",
            "visual_user"
        ]

        for account in accounts:
            driver.get("https://www.saucedemo.com/")
            
            driver.find_element(By.ID, "user-name").send_keys(account)
            driver.find_element(By.ID, "password").send_keys("secret_sauce")
            
            start_time = time.time()
            driver.find_element(By.ID, "login-button").click()
            
            try:
                WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
                end_time = time.time()
                duration = end_time - start_time
                print(f"{account:<25} | {'[PASS]':<10} | {duration:.2f}s")
            except:
                end_time = time.time()
                duration = end_time - start_time
                print(f"{account:<25} | {'[FAIL]':<10} | {duration:.2f}s (Lỗi)")
                
            driver.delete_all_cookies()

        print("\nKIỂM THỬ: CÁC TRƯỜNG HỢP ĐĂNG NHẬP SAI")
        print(f"{'KỊCH BẢN':<25} | {'TRẠNG THÁI':<10} | {'THỜI GIAN':<12} | {'THÔNG BÁO LỖI'}")
        
        invalid_scenarios = [
            {"name": "Sai tài khoản", "user": "taikhoan_sai", "pass": "secret_sauce"},
            {"name": "Sai mật khẩu", "user": "standard_user", "pass": "matkhau_sai"},
            {"name": "Bỏ trống tài khoản", "user": "", "pass": "secret_sauce"},
            {"name": "Bỏ trống mật khẩu", "user": "standard_user", "pass": ""},
            {"name": "Bỏ trống cả hai", "user": "", "pass": ""}
        ]

        for case in invalid_scenarios:
            driver.get("https://www.saucedemo.com/")
            
            driver.find_element(By.ID, "user-name").send_keys(case["user"])
            driver.find_element(By.ID, "password").send_keys(case["pass"])
            
            start_time = time.time()
            driver.find_element(By.ID, "login-button").click()
            
            try:
                error_element = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
                )
                end_time = time.time()
                duration = end_time - start_time
                
                if "inventory.html" not in driver.current_url:
                    print(f"{case['name']:<25} | {'[PASS]':<10} | {duration:.2f}s{'':<7} | {error_element.text}")
                else:
                    print(f"{case['name']:<25} | {'[FAIL]':<10} | {duration:.2f}s{'':<7} | Lỗi: Bị chuyển trang")
            except:
                end_time = time.time()
                duration = end_time - start_time
                print(f"{case['name']:<25} | {'[FAIL]':<10} | {duration:.2f}s{'':<7} | Không hiển thị lỗi")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=0)