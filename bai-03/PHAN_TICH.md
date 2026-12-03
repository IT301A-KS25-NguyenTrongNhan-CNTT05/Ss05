# Phân tích và thiết kế J&T Waybill Check CLI

## 1. Phân tích Input / Output và Luồng chương trình

### Bảng Input / Output các chức năng

| Chức năng | Input | Output (Trường hợp thường) | Output (Các bẫy / Ngoại lệ) |
| :--- | :--- | :--- | :--- |
| **1.1. Kiểm tra một mã** | Chuỗi mã vận đơn (vd: `"jt 8402-1937-52"`) | `Mã JT8402193752 hợp lệ.` | - Sai định dạng (không bắt đầu `JT`, thiếu/thừa số, lẫn chữ): `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.`<br>- Đúng dạng nhưng sai số cuối: `Mã <mã> sai chữ số kiểm tra.` |
| **1.2. Tính chữ số kiểm tra** | Chuỗi 9 chữ số đầu (vd: `"260455901"`) | `Mã đầy đủ: JT2604559019` | - Không đủ/thừa 9 chữ số hoặc có ký tự không phải số: `Lỗi: Cần nhập đúng 9 chữ số.` |
| **2. Nhận đơn** | Mã vận đơn, tên người nhận | Nhận thành công, thêm vào danh sách và thông báo xác nhận. | - Sai định dạng / sai Luhn: báo lỗi tương ứng như chức năng 1.<br>- Mã đã tồn tại trong danh sách: báo lỗi nhận trùng (theo docstring của `receive`).<br>- Tên người nhận rỗng / toàn dấu cách: báo lỗi thiếu tên người nhận. |
| **3. Kiểm tra lô mã đối tác** | Chuỗi các mã cách nhau bởi dấu `,` | `Hợp lệ <a>/<n> mã.` và `Mã sai: <mã1>, <mã2>` (giữ đúng thứ tự) | - Lô rỗng: `Hợp lệ 0/0 mã.` (không in dòng `Mã sai:`).<br>- Lô hợp lệ 100% (`a == n`): chỉ in `Hợp lệ <a>/<n> mã.`, không in dòng `Mã sai:`. |
| **4. Xem đơn đã nhận** | Không có | Danh sách các đơn đã nhận (mã vận đơn, người nhận). | - Danh sách trống: thông báo chưa có đơn nào. |
| **5. Thoát** | Lựa chọn `5` | Kết thúc vòng lặp menu và thoát chương trình. | - Nhập sai ở menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>- Nhập sai ở menu phụ: `Lựa chọn không hợp lệ.` |

### Luồng chương trình chính (`main.py`)
```text
1. Khởi tạo danh sách đơn hàng ban đầu từ make_parcels().
2. Lặp vô hạn (while True):
   a. In menu chính (1 đến 5).
   b. Đọc lựa chọn của nhân viên (strip khoảng trắng).
   c. Nếu chọn "1":
      - In menu phụ (1. Kiểm tra một mã  2. Tính chữ số kiểm tra).
      - Nếu chọn "1": nhập mã -> làm sạch -> kiểm tra hợp lệ -> in kết quả.
      - Nếu chọn "2": nhập 9 chữ số -> tính chữ số kiểm tra -> in "Mã đầy đủ: JT...".
      - Nếu nhập khác: in "Lựa chọn không hợp lệ.".
   d. Nếu chọn "2":
      - Nhập mã vận đơn và tên người nhận -> gọi receive(...) -> in thông báo thành công hoặc lỗi.
   e. Nếu chọn "3":
      - Nhập chuỗi lô mã -> tách theo dấu phẩy -> lọc các mã sai bằng invalid_codes() -> in tỷ lệ hợp lệ và danh sách mã sai (nếu có).
   f. Nếu chọn "4":
      - In danh sách các đơn đã nhận hiện có.
   g. Nếu chọn "5":
      - Thoát vòng lặp (break).
   h. Nếu nhập khác:
      - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".