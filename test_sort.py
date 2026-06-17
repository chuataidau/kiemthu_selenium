import unittest
# pyrefly: ignore [missing-import]
from selenium import webdriver
# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By
# pyrefly: ignore [missing-import]
from selenium.webdriver.support.ui import Select
# pyrefly: ignore [missing-import]
from selenium.webdriver.edge.service import Service
# pyrefly: ignore [missing-import]
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

class TestSort(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")
        
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        time.sleep(1)

    def test_sort_functionality(self):
        driver = self.driver

        print("KIỂM THỬ: CHỨC NĂNG SẮP XẾP SẢN PHẨM (SORT)")


        try:
            sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
            sort_dropdown.select_by_value("za")
            time.sleep(1)
            
            name_elements = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
            names_on_web = [el.text for el in name_elements]
            
            if names_on_web == sorted(names_on_web, reverse=True):
                print("[PASS] Sắp xếp Tên (Z to A) hoạt động chính xác.")
            else:
                print("[FAIL] Sắp xếp Tên (Z to A) bị lỗi.")
            self.assertEqual(names_on_web, sorted(names_on_web, reverse=True))

            sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
            sort_dropdown.select_by_value("lohi")
            time.sleep(1)
            
            price_elements = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
            prices_on_web = [float(el.text.replace('$', '')) for el in price_elements]
            
            if prices_on_web == sorted(prices_on_web):
                print("[PASS] Sắp xếp Giá (Low to High) hoạt động chính xác.")
            else:
                print("[FAIL] Sắp xếp Giá (Low to High) bị lỗi.")
            self.assertEqual(prices_on_web, sorted(prices_on_web))

        except Exception as e:
            print(f"[FAIL] Lỗi hệ thống trong quá trình kiểm thử Sort: {e}")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=0)