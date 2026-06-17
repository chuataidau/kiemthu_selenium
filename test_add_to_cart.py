import unittest
# pyrefly: ignore [missing-import]
from selenium import webdriver
# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By
# pyrefly: ignore [missing-import]
from selenium.webdriver.edge.service import Service
# pyrefly: ignore [missing-import]
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

class TestCartAndCheckout(unittest.TestCase):
    def setUp(self):
        # Khởi tạo trình duyệt
        self.driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")
        
        # Tiền điều kiện: Đăng nhập
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        time.sleep(2)

    def test_full_shopping_flow(self):
        driver = self.driver
        
        print("KIỂM THỬ: QUY TRÌNH MUA HÀNG (THÊM, XÓA, CHECKOUT)")

        # -----------------------------------------------------
        # BƯỚC 1: THÊM 3 SẢN PHẨM
        # -----------------------------------------------------
        try:
            driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
            driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
            driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
            time.sleep(3)
            
            # Kiểm tra giỏ hàng có số 3
            cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
            if cart_badge == "3":
                print("[PASS] BƯỚC 1 | Đã thêm thành công 3 sản phẩm vào giỏ hàng.")
            else:
                print(f"[FAIL] BƯỚC 1 | Lỗi số lượng: hiện có {cart_badge} sản phẩm.")
        except Exception as e:
            print(f"[FAIL] BƯỚC 1 | Lỗi không tìm thấy nút thêm: {e}")

        # -----------------------------------------------------
        # BƯỚC 2: XÓA 1 SẢN PHẨM (Balo)
        # -----------------------------------------------------
        try:
            # Sau khi thêm, ID của nút Add sẽ tự động đổi thành nút Remove
            driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
            time.sleep(3)
            
            # Kiểm tra giỏ hàng bị tụt xuống số 2
            cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
            if cart_badge == "2":
                print("[PASS] BƯỚC 2 | Đã bấm xóa 1 sản phẩm (Balo), giỏ hàng còn 2.")
            else:
                print(f"[FAIL] BƯỚC 2 | Lỗi xóa sản phẩm: hiện có {cart_badge} sản phẩm.")
        except Exception as e:
            print(f"[FAIL] BƯỚC 2 | Lỗi trong quá trình xóa: {e}")

        # -----------------------------------------------------
        # BƯỚC 3: KIỂM THỬ QUY TRÌNH CHECKOUT (THANH TOÁN)
        # -----------------------------------------------------
        try:
            # Click icon giỏ hàng để chuyển trang
            driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
            time.sleep(3)
            
            # Bấm nút Checkout
            driver.find_element(By.ID, "checkout").click()
            time.sleep(3)
            
            # Điền thông tin nhận hàng
            driver.find_element(By.ID, "first-name").send_keys("Vuong")
            driver.find_element(By.ID, "last-name").send_keys("Dao")
            driver.find_element(By.ID, "postal-code").send_keys("100000")
            driver.find_element(By.ID, "continue").click()
            time.sleep(3)
            
            # Bấm Finish để hoàn tất đơn hàng ở trang tổng quan
            driver.find_element(By.ID, "finish").click()
            time.sleep(3)
            
            # Xác thực Checkout thành công bằng cách đọc thẻ tiêu đề thông báo
            complete_header = driver.find_element(By.CLASS_NAME, "complete-header").text
            if "Thank you for your order!" in complete_header:
                print("[PASS] BƯỚC 3 | Checkout thành công! Nhận được dòng chữ 'Thank you...'.")
            else:
                print("[FAIL] BƯỚC 3 | Checkout không thành công, không thấy dòng cảm ơn.")
                
        except Exception as e:
            print(f"[FAIL] BƯỚC 3 | Lỗi hệ thống trong quy trình thanh toán: {e}")

        # Dừng 3 giây để bạn kịp nhìn màn hình hoàn tất đặt hàng
        time.sleep(3) 

    def tearDown(self):
        # Đã mở lại hàm này. Trình duyệt tự động đóng sau khi test để giải phóng RAM cho máy tính.
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=0)