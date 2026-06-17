# Báo Cáo Thực Hành Kiểm Thử Tự Động Với Selenium

## 1. Giới thiệu
- **Mục tiêu:** Thực hành Selenium bằng cách xây dựng tối thiểu 03 test case kiểm thử tự động cho một website.
- **Website mục tiêu:** [SauceDemo](https://www.saucedemo.com/)
- **Ngôn ngữ & Framework:** Python, Selenium WebDriver, thư viện Unittest.
- **Danh sách Test Cases:**
  1. `test_login.py`: Kiểm thử các kịch bản đăng nhập (đúng/sai/thiếu thông tin, đo hiệu suất).
  2. `test_sort.py`: Kiểm thử chức năng sắp xếp sản phẩm (Theo tên và Giá).
  3. `test_add_to_cart.py`: Kiểm thử luồng mua hàng (Thêm/xóa sản phẩm vào giỏ, Checkout).

---

## 2. Các bước chuẩn bị và Cài đặt

Cài đặt các thư viện cần thiết bằng lệnh:
```bash
pip install selenium webdriver-manager
```
![Cài đặt thư viện](./img/caithuvien.png)

---

## 3. Các kịch bản kiểm thử (Test Cases)

### Test Case 1: Kiểm thử Đăng nhập (`test_login.py`)
- **Mô tả kịch bản:** Thực hiện vòng lặp để test với nhiều loại tài khoản (hợp lệ, bị lỗi, glitch hiệu suất) đồng thời đo lường thời gian phản hồi. Kiểm thử các trường hợp đăng nhập sai (sai tài khoản, sai mật khẩu, bỏ trống).
- **Hình ảnh minh họa các trường hợp:**
  - **Giao diện trang Login:**
    ![Giao diện Login](./img/login.png)
  - **Bỏ trống thông tin:**
    ![Điền thiếu thông tin](./img/logindienthieu.png)
  - **Sai mật khẩu:**
    ![Sai password](./img/loginsaipass.png)
  - **Đăng nhập thành công:**
    ![Đăng nhập thành công](./img/loginthanhcong.png)
- **Kết quả trả về ở Terminal:**
  ![Kết quả kiểm thử Login](./img/ketquakiemthulogin.png)

---

### Test Case 2: Kiểm thử Chức năng Sắp xếp Sản phẩm (`test_sort.py`)
- **Mô tả kịch bản:** Đăng nhập thành công và tiến hành sử dụng bộ lọc. Kiểm tra sắp xếp theo Tên (Z to A) và theo Giá (Low to High), sau đó so sánh giá trị trên Web với mảng dữ liệu đã được xử lý bằng Python xem có khớp hay không.
- **Hình ảnh minh họa:**
  - **Chức năng Sort sản phẩm:**
    ![Sort sản phẩm](./img/sortsanpham.png)
- **Kết quả trả về ở Terminal:**
  ![Báo cáo kiểm thử Sort](./img/baocaokiemthuSort.png)

---

### Test Case 3: Kiểm thử Quy trình Mua hàng (`test_add_to_cart.py`)
- **Mô tả kịch bản:** Luồng End-to-End mua hàng gồm 3 bước:
  1. Thêm 3 sản phẩm vào giỏ hàng và kiểm tra Badge.
  2. Xóa 1 sản phẩm khỏi giỏ hàng.
  3. Điền thông tin giao hàng và Checkout (Thanh toán).
- **Hình ảnh minh họa quá trình:**
  - **Thêm 1 sản phẩm vào giỏ hàng:**
    ![Thêm 1 sản phẩm](./img/them1sanpham.png)
  - **Thêm nhiều sản phẩm (3 sản phẩm) vào giỏ hàng:**
    ![Thêm nhiều sản phẩm](./img/themnhieusanpham.png)
  - **Xóa bớt 1 sản phẩm khỏi giỏ hàng:**
    ![Xóa 1 sản phẩm](./img/xoa1sanpham.png)
  - **Quá trình Checkout:**
    ![Quá trình Checkout](./img/checkout.png)
  - **Checkout thành công:**
    ![Checkout thành công](./img/checkoutthanhcong.png)
- **Kết quả trả về ở Terminal:**
  ![Báo cáo test luồng mua hàng](./img/baocaotestmuahang.png)

---

## 4. Tổng kết
- Cả 3 Test script đều được viết bằng mô hình Unittest và bắt được các thông báo Pass/Fail đầy đủ khi chạy tự động trên trình duyệt Edge.
- Quy trình mua hàng tự động chạy thành công, mô phỏng đúng các thao tác người dùng.