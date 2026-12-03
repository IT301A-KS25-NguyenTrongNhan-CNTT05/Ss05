"""Chương trình giao diện dòng lệnh ZaloPay Wallet History CLI."""

from vi_dien_tu import (
    RECURSION_SAFE,
    add_tx,
    balance,
    benchmark,
    format_vnd,
    largest_spend,
    make_big_txs,
    make_txs,
    net_loop,
    recursion_fails,
)


def print_main_menu():
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def handle_view_balance(txs):
    total, method = balance(txs)
    count = len(txs)
    print(f"Số dư: {format_vnd(total)} (tính bằng {method}, {count} giao dịch)")
    if count <= RECURSION_SAFE:
        top_spend = largest_spend(txs)
        if top_spend is None:
            print("Khoản chi lớn nhất: Chưa có khoản chi")
        else:
            print(f"Khoản chi lớn nhất: {top_spend[0]} {format_vnd(top_spend[2])}")


def handle_add_tx(txs):
    raw_type = input("Loại (NAP/CHI): ")
    raw_amount = input("Số tiền (đồng): ")
    try:
        new_tx = add_tx(txs, raw_type, raw_amount)
        current_balance = net_loop(txs)
        print(f"Đã ghi {new_tx[0]}. Số dư: {format_vnd(current_balance)}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_load_big(txs):
    txs[:] = make_txs() + make_big_txs(20000)
    print(f"Đã nạp lịch sử {len(txs)} giao dịch.")


def handle_benchmark():
    rows = benchmark((200, 400, 800), number=100)
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, rec_ms, loop_ms in rows:
        print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")
    failed = recursion_fails(5000)
    status = "gặp RecursionError" if failed else "không gặp RecursionError"
    print(f"Đệ quy với 5000 giao dịch: {status}")


def main():
    txs = make_txs()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_view_balance(txs)
        elif choice == "2":
            handle_add_tx(txs)
        elif choice == "3":
            handle_load_big(txs)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã đăng xuất ví. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()