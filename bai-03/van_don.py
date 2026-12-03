"""Xử lý nghiệp vụ kiểm tra mã vận đơn J&T Express theo thuật toán Luhn."""


def make_parcels():
    """Có sẵn: Trả về danh sách 3 đơn hàng mẫu đã nhận tại bưu cục."""
    return [
        ["JT8402193752", "Nguyễn Văn An"],
        ["JT1234567897", "Trần Thị Bình"],
        ["JT9876543217", "Lê Hoàng Nam"],
    ]


def clean(text):
    """Đệ quy: Xóa dấu cách, dấu gạch ngang và chuyển sang chữ in hoa."""
    # Trường hợp cơ sở: chuỗi rỗng
    if text == "":
        return ""
    first_char = text[0]
    # Phần ghép: bỏ qua dấu cách và gạch ngang, giữ ký tự khác ở dạng in hoa
    if first_char in (" ", "-"):
        return clean(text[1:])
    return first_char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Đệ quy: Tính tổng Luhn từ chữ số cuối sang trái."""
    # Trường hợp cơ sở: không còn chữ số nào
    if digits == "":
        return 0
    last_digit = int(digits[-1])
    # Phần ghép: nhân đôi nếu double=True (trừ 9 nếu > 9) rồi cộng phần còn lại
    if double:
        value = last_digit * 2
        if value > 9:
            value -= 9
    else:
        value = last_digit
    return value + luhn_sum(digits[:-1], not double)


def check_digit(base_digits):
    """Tính chữ số kiểm tra Luhn (0-9) cho chuỗi 9 chữ số đầu."""
    if len(base_digits) != 9 or not base_digits.isdigit():
        raise ValueError("Cần đúng 9 chữ số")
    total = luhn_sum(base_digits, True)
    return (10 - (total % 10)) % 10


def normalize(raw_code):
    """Làm sạch và kiểm tra định dạng mã vận đơn (JT + 10 chữ số)."""
    code = clean(raw_code)
    if len(code) != 12 or not code.startswith("JT") or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(raw_code):
    """Trả về True nếu mã vận đơn đúng định dạng và đúng chữ số kiểm tra Luhn."""
    try:
        code = normalize(raw_code)
    except ValueError:
        return False
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Đệ quy: Lọc các mã không hợp lệ trong danh sách codes, giữ nguyên thứ tự."""
    # Trường hợp cơ sở: danh sách rỗng
    if not codes:
        return []
    first_cleaned = clean(codes[0])
    # Phần ghép: giữ lại mã nếu không hợp lệ và nối với kết quả phần còn lại
    if not is_valid(first_cleaned):
        return [first_cleaned] + invalid_codes(codes[1:])
    return invalid_codes(codes[1:])


def receive(parcels, raw_code, receiver):
    """Nhận đơn mới vào danh sách parcels. Ném ValueError nếu dữ liệu sai."""
    code = normalize(raw_code)
    if luhn_sum(code[2:], False) % 10 != 0:
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    clean_receiver = " ".join(receiver.split())
    if not clean_receiver:
        raise ValueError("Người nhận không được để trống")

    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    new_parcel = [code, clean_receiver]
    parcels.append(new_parcel)
    return new_parcel