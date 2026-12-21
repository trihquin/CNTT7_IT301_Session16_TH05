"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if not (
        len(normalized_code) == 6
        and normalized_code.startswith("DMX")
        and normalized_code[3:].isascii()
        and normalized_code[3:].isdigit()
    ):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    if any(item[0].upper() == normalized_code for item in products):
        raise ValueError(f"Mã đã có: {normalized_code}")

    cleaned_name = name.strip() if isinstance(name, str) else ""
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_error = "Giá phải là số nguyên từ 10 đến 100000"
    if isinstance(price_text, bool):
        raise ValueError(price_error)
    raw_price = price_text.strip() if isinstance(price_text, str) else str(price_text)
    try:
        price_value = int(raw_price)
    except ValueError:
        raise ValueError(price_error)
    if not (10 <= price_value <= 100000):
        raise ValueError(price_error)

    products.append([normalized_code, cleaned_name, price_value])
    return normalized_code


def _selection_sort_count(items):
    """Selection sort theo (giá, mã) tăng dần; trả số phép so sánh hai sản phẩm."""
    total = len(items)
    comparisons = 0
    for i in range(total - 1):
        min_idx = i
        min_key = (items[i][2], items[i][0])
        for j in range(i + 1, total):
            comparisons += 1
            cand_key = (items[j][2], items[j][0])
            if cand_key < min_key:
                min_idx = j
                min_key = cand_key
        if min_idx != i:
            items[i], items[min_idx] = items[min_idx], items[i]
    return comparisons


def _bubble_sort_count(items):
    """Bubble sort có cờ dừng sớm theo (giá, mã) tăng dần; trả số phép so sánh."""
    total = len(items)
    comparisons = 0
    for end_idx in range(total - 1, 0, -1):
        swapped = False
        for idx in range(end_idx):
            comparisons += 1
            if (items[idx][2], items[idx][0]) > (items[idx + 1][2], items[idx + 1][0]):
                items[idx], items[idx + 1] = items[idx + 1], items[idx]
                swapped = True
        if not swapped:
            break
    return comparisons


def _insertion_sort_count(items):
    """Insertion sort theo (giá, mã) tăng dần; đếm cả lần so sánh làm vòng lặp dừng."""
    total = len(items)
    comparisons = 0
    for i in range(1, total):
        current_item = items[i]
        current_key = (current_item[2], current_item[0])
        scan_pos = i - 1
        while scan_pos >= 0:
            comparisons += 1
            if (items[scan_pos][2], items[scan_pos][0]) > current_key:
                items[scan_pos + 1] = items[scan_pos]
                scan_pos -= 1
            else:
                break
        items[scan_pos + 1] = current_item
    return comparisons


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Sao chép dữ liệu để giữ nguyên danh sách gốc
    copied_items = [row[:] for row in products]
    if algorithm == "selection":
        comp_count = _selection_sort_count(copied_items)
    elif algorithm == "bubble":
        comp_count = _bubble_sort_count(copied_items)
    else:
        comp_count = _insertion_sort_count(copied_items)

    return copied_items, comp_count


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    results = []
    for size in sizes:
        # Dựng bộ dữ liệu ngẫu nhiên trước khi bấm giờ để chỉ đo phần sắp xếp
        dataset = [
            [f"DMX{idx % 1000:03d}", f"Sản phẩm {idx}", rng.randint(10, 100000)]
            for idx in range(size)
        ]
        # Mỗi lần gọi sort_products tự tạo bản sao nên cả ba thuật toán nhận cùng đầu vào
        elapsed_ms = [
            timeit.timeit(lambda alg=alg: sort_products(dataset, alg), number=1) * 1000.0
            for alg in ALGORITHMS
        ]
        results.append((size, elapsed_ms[0], elapsed_ms[1], elapsed_ms[2]))
    return results
