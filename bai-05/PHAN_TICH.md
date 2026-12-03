# Phân tích và thiết kế ZaloPay Wallet History CLI

## 1. Phân tích Input / Output và Luồng chương trình

### Bảng Input / Output các chức năng

| Chức năng | Input | Output (Trường hợp thường) | Output (Các bẫy / Ngoại lệ) |
| :--- | :--- | :--- | :--- |
| **1. Xem số dư & khoản chi lớn nhất** | Danh sách giao dịch `txs` hiện tại | - Nếu `len(txs) <= 500`:<br>`Số dư: <tiền> (tính bằng đệ quy, <n> giao dịch)`<br>`Khoản chi lớn nhất: <mã> <tiền>`<br>- Nếu `len(txs) > 500`:<br>`Số dư: <tiền> (tính bằng vòng lặp, <n> giao dịch)` | - Không có giao dịch `CHI`: `largest_spend` trả `None`, màn hình in `Khoản chi lớn nhất: Chưa có khoản chi`.<br>- Hai khoản chi bằng nhau: lấy khoản đứng trước.<br>- Lịch sử 100.000 giao dịch: dùng vòng lặp `net_loop`, chạy dưới 2 giây, không gặp `RecursionError`. |
| **2. Nạp hoặc chi** | `raw_type` (`NAP`/`CHI`), `raw_amount` (chuỗi số tiền) | `Đã ghi <mã>. Số dư: <số dư mới>` (mã tự tăng `ZP007`, `ZP008`...) | - Sai loại: `Lỗi: Loại phải là NAP hoặc CHI`<br>- Số tiền `<= 0`, số thập phân hoặc chữ: `Lỗi: Số tiền phải là số nguyên dương`<br>- Chi vượt số dư: `Lỗi: Số dư không đủ: còn <số dư>` (chi đúng bằng số dư thì hợp lệ). |
| **3. Nạp lịch sử dài** | Không có | Thêm 20.000 giao dịch giả lập vào `txs` và in `Đã nạp lịch sử <tổng> giao dịch.` | - Đẩy tổng giao dịch vượt ngưỡng `RECURSION_SAFE = 500` để chức năng 1 tự động chuyển sang vòng lặp. |
| **4. Đo đệ quy & vòng lặp** | Không có | Bảng thời gian chạy trung bình (ms) cho `n = 200, 400, 800` và dòng kiểm tra `Đệ quy với 5000 giao dịch: gặp RecursionError`. | - Bắt trọn ngoại lệ `RecursionError` bên trong `recursion_fails(5000)` để chương trình không bị sập. |
| **5. Thoát** | Lựa chọn `5` | `Đã đăng xuất ví. Tạm biệt!` và kết thúc chương trình | - Nhập sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Luồng chương trình chính (`main.py`)
```text
1. Khởi tạo danh sách giao dịch ban đầu txs = make_txs().
2. Lặp vô hạn (while True):
   a. Hiển thị menu chính (1-5) và đọc lựa chọn choice.
   b. Nếu choice == "1":
      - Gọi total, method = balance(txs) -> in số dư, phương pháp tính và số giao dịch.
      - Nếu len(txs) <= RECURSION_SAFE: gọi largest_spend(txs) và in khoản chi lớn nhất.
   c. Nếu choice == "2":
      - Đọc loại giao dịch và số tiền -> gọi add_tx(txs, ...) -> in xác nhận hoặc bắt ValueError in "Lỗi: ...".
   d. Nếu choice == "3":
      - Nối thêm make_big_txs(20000) vào txs -> in tổng số giao dịch hiện có.
   e. Nếu choice == "4":
      - Gọi benchmark((200, 400, 800)) -> in bảng số đo ms.
      - Gọi recursion_fails(5000) -> in kết quả kiểm tra RecursionError.
   f. Nếu choice == "5":
      - In "Đã đăng xuất ví. Tạm biệt!" và thoát vòng lặp (break).
   g. Khác:
      - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".