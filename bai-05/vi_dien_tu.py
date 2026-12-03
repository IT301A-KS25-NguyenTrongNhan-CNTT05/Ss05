"""Xử lý nghiệp vụ lịch sử giao dịch và tính số dư ví ZaloPay."""

import timeit

RECURSION_SAFE = 500


def make_txs():
    """Có sẵn: Trả về 6 giao dịch mẫu ban đầu (số dư 411.000đ)."""
    return [
        ["ZP001", "NAP", 500000],
        ["ZP002", "CHI", 45000],
        ["ZP003", "CHI", 120000],
        ["ZP004", "NAP", 200000],
        ["ZP005", "CHI", 84000],
        ["ZP006", "CHI", 40000],
    ]


def make_big_txs(n):
    """Có sẵn: Tạo danh sách n giao dịch giả lập."""
    txs = []
    for i in range(1, n + 1):
        code = f"ZP{i:03d}"
        if i % 3 == 0:
            txs.append([code, "CHI", 10000])
        else:
            txs.append([code, "NAP", 20000])
    return txs


def format_vnd(amount):
    """Định dạng số tiền nguyên thành chuỗi có dấu chấm ngăn cách hàng nghìn + đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    """Đệ quy theo chỉ số i: Tính tổng số dư từ giao dịch thứ i đến hết danh sách."""
    # Trường hợp cơ sở: chỉ số vượt quá độ dài danh sách
    if i >= len(txs):
        return 0
    _, tx_type, amount = txs[i]
    # Phần ghép: cộng hoặc trừ giao dịch hiện tại rồi gọi đệ quy cho chỉ số i + 1
    current = amount if tx_type == "NAP" else -amount
    return current + net_rec(txs, i + 1)


def net_loop(txs):
    """Vòng lặp: Tính tổng số dư của toàn bộ danh sách giao dịch."""
    total = 0
    for _, tx_type, amount in txs:
        if tx_type == "NAP":
            total += amount
        else:
            total -= amount
    return total


def balance(txs):
    """Chọn tự động đệ quy hoặc vòng lặp dựa trên RECURSION_SAFE."""
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"
    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    """Đệ quy theo chỉ số i: Tìm giao dịch CHI có số tiền lớn nhất (bằng nhau lấy trước)."""
    # Trường hợp cơ sở: hết danh sách giao dịch
    if i >= len(txs):
        return None
    best_rest = largest_spend(txs, i + 1)
    current = txs[i]
    # Phần ghép: so sánh giao dịch CHI hiện tại với kết quả lớn nhất phần còn lại
    if current[1] != "CHI":
        return best_rest
    if best_rest is None or current[2] >= best_rest[2]:
        return current
    return best_rest


def add_tx(txs, raw_type, raw_amount):
    """Kiểm tra dữ liệu và thêm giao dịch mới vào cuối danh sách txs."""
    tx_type = raw_type.strip().upper()
    if tx_type not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")

    amount_str = raw_amount.strip()
    if not amount_str.isdigit() or int(amount_str) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    amount = int(amount_str)

    if tx_type == "CHI":
        current_balance = net_loop(txs)
        if amount > current_balance:
            raise ValueError(f"Số dư không đủ: còn {format_vnd(current_balance)}")

    next_index = len(txs) + 1
    code = f"ZP{next_index:03d}"
    new_tx = [code, tx_type, amount]
    txs.append(new_tx)
    return new_tx


def recursion_fails(n):
    """Trả về True nếu net_rec gặp RecursionError với n giao dịch, ngược lại False."""
    sample = make_big_txs(n)
    try:
        net_rec(sample)
        return False
    except RecursionError:
        return True


def benchmark(sizes=(200, 400, 800), number=100):
    """Đo thời gian chạy (ms) của net_rec và net_loop với các kích thước sizes."""
    results = []
    for n in sizes:
        sample = make_big_txs(n)
        rec_sec = timeit.timeit(lambda: net_rec(sample), number=number)
        loop_sec = timeit.timeit(lambda: net_loop(sample), number=number)
        rec_ms = (rec_sec / number) * 1000
        loop_ms = (loop_sec / number) * 1000
        results.append((n, rec_ms, loop_ms))
    return results