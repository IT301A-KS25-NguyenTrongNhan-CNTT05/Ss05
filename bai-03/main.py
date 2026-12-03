"""Chương trình giao diện dòng lệnh J&T Waybill Check CLI."""

from van_don import (
    check_digit,
    clean,
    invalid_codes,
    is_valid,
    make_parcels,
    normalize,
    receive,
)


def print_main_menu():
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def handle_check_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        try:
            code = normalize(raw_code)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        raw_digits = clean(input("9 chữ số đầu: "))
        try:
            digit = check_digit(raw_digits)
            print(f"Mã đầy đủ: JT{raw_digits}{digit}")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_receive(parcels):
    raw_code = input("Mã vận đơn: ")
    receiver = input("Người nhận: ")
    try:
        new_parcel = receive(parcels, raw_code, receiver)
        print(f"Đã nhận {new_parcel[0]} cho {new_parcel[1]}. Có {len(parcels)} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_batch_check():
    raw_input = input("Danh sách mã (cách nhau bởi dấu phẩy): ").strip()
    if not raw_input:
        print("Hợp lệ 0/0 mã.")
        return
    codes = [item for item in raw_input.split(",") if item.strip() != ""]
    total = len(codes)
    if total == 0:
        print("Hợp lệ 0/0 mã.")
        return
    bad = invalid_codes(codes)
    valid_count = total - len(bad)
    print(f"Hợp lệ {valid_count}/{total} mã.")
    if bad:
        print("Mã sai:", ", ".join(bad))


def handle_list_parcels(parcels):
    for index, parcel in enumerate(parcels, start=1):
        print(f"{index}. {parcel[0]} | {parcel[1]}")


def main():
    parcels = make_parcels()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_check_menu()
        elif choice == "2":
            handle_receive(parcels)
        elif choice == "3":
            handle_batch_check()
        elif choice == "4":
            handle_list_parcels(parcels)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()