"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def _view_sorted_products(products):
    """Hiển thị menu phụ chọn thuật toán và in danh sách sản phẩm cùng số phép so sánh."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")
    alg_choice = input("Chọn thuật toán (1-3): ").strip()
    if alg_choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return

    selected_alg = ALGORITHMS[int(alg_choice) - 1]
    sorted_items, comparisons = sort_products(products, selected_alg)
    for code, name, price in sorted_items:
        print(f"{code} | {name} | {price} nghìn")
    print(f"Số phép so sánh: {comparisons}")


def _run_benchmark():
    """Chạy đo thời gian 3 thuật toán với n = 500, 1000, 2000 và in bảng kết quả."""
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for size, ms_sel, ms_bub, ms_ins in bench([500, 1000, 2000]):
        print(f"{size} | {ms_sel:.1f} | {ms_bub:.1f} | {ms_ins:.1f}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            _view_sorted_products(products)
        elif choice == "2":
            code_in = input("Mã sản phẩm: ")
            name_in = input("Tên sản phẩm: ")
            price_in = input("Giá (nghìn đồng): ")
            try:
                added_code = add_product(products, code_in, name_in, price_in)
                print(f"Đã thêm {added_code}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            _run_benchmark()
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
