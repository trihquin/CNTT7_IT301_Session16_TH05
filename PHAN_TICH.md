# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem sản phẩm theo giá** (`sort_products`) | Lựa chọn menu chính `'1'` (`str`), lựa chọn menu phụ `'1'` (Selection), `'2'` (Bubble), hoặc `'3'` (Insertion) (`str`) | In danh sách xếp theo `(giá tăng dần, mã tăng dần)` dạng `<mã> \| <tên> \| <giá> nghìn`, theo sau là dòng `Số phép so sánh: <k>`. | **Bẫy 1 (cùng giá):** `DMX101` và `DMX102` cùng `690` → `DMX101` luôn đứng trước `DMX102` ở cả 3 thuật toán.<br>**Bẫy 2 (đếm đúng):** 100 SP đã xếp → `4950 / 99 / 99`; 100 SP xếp ngược → `4950 / 4950 / 4950`; rỗng → `0`.<br>**Bẫy 5 (không sửa gốc):** `products` giữ nguyên thứ tự nhập; gọi sai tên thuật toán báo `ValueError("Thuật toán phải là selection, bubble hoặc insertion")`.<br>**Menu phụ sai** (ví dụ `'5'`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| **2. Thêm sản phẩm** (`add_product`) | `code: str` (`DMX` + 3 chữ số, không phân biệt hoa/thường), `name: str` (không rỗng), `price_text: str` (số nguyên `10..100000`) | Chuẩn hóa mã in hoa, thêm `[mã, tên, giá]` vào cuối `products`, in `Đã thêm <MÃ>`. | **Bẫy 3 (dữ liệu sai — không đổi `products`):**<br>- Mã sai dạng (`DMX12`, `ABC123`, `DMX12A`, `""`): `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>- Mã trùng (`dmx101`): `Lỗi: Mã đã có: DMX101`<br>- Tên rỗng / toàn khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`<br>- Giá ngoài `[10, 100000]`, thập phân (`1.5`), âm (`-5`), chữ (`x`): `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| **3. Đo thời gian ba thuật toán** (`bench`) | Lựa chọn menu chính `'3'` (`str`); tự chạy với `sizes = [500, 1000, 2000]` | In tiêu đề `n \| selection (ms) \| bubble (ms) \| insertion (ms)` và 3 dòng kết quả thời gian tính bằng mili-giây (`:.1f`). | **Bẫy 4 (đo đúng phần cần đo):** Bộ dữ liệu ngẫu nhiên (`random.Random(5)`) được dựng sẵn **ngoài** khối `timeit.timeit(..., number=1)`; mỗi thuật toán tự chép bản sao trong `sort_products` nên nhận đúng cùng một đầu vào chưa xếp. |
| **4. Thoát / Menu chính sai** | Lựa chọn `'4'` hoặc ký tự ngoài `'1'..'4'` (`str`) | Nhập `'4'` in `Tạm biệt!` và kết thúc vòng lặp. | Nhập sai menu chính (ví dụ `'x'`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và tiếp tục vòng lặp. |

## 2. Luồng chương trình (cả menu phụ)

```text
B1. Khởi tạo danh sách sản phẩm mẫu: products = make_products().
B2. Lặp vô hạn (while True):
    B2.1. In menu chính (show_menu): 1. Xem sản phẩm theo giá, 2. Thêm sản phẩm,
          3. Đo thời gian ba thuật toán, 4. Thoát.
    B2.2. Đọc lựa chọn choice = input("Chọn chức năng (1-4): ").strip().
    B2.3. Rẽ nhánh theo choice:
          - Nếu choice == "1" (Xem sản phẩm theo giá — menu phụ):
              + In menu phụ: "1. Selection sort", "2. Bubble sort", "3. Insertion sort".
              + Đọc alg_choice = input("Chọn thuật toán (1-3): ").strip().
              + Nếu alg_choice không thuộc {"1", "2", "3"}:
                  in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3." và quay lại B2.
              + Lấy selected_alg = ALGORITHMS[int(alg_choice) - 1].
              + Gọi sorted_items, comparisons = sort_products(products, selected_alg).
              + In từng dòng "<mã> | <tên> | <giá> nghìn" và dòng "Số phép so sánh: <comparisons>".
          - Nếu choice == "2" (Thêm sản phẩm):
              + Đọc Mã sản phẩm, Tên sản phẩm, Giá (nghìn đồng).
              + Gọi add_product(...) trong try/except ValueError:
                * Thành công: in "Đã thêm <mã>".
                * Có lỗi: in "Lỗi: <thông báo>".
          - Nếu choice == "3" (Đo thời gian ba thuật toán):
              + In dòng tiêu đề "n | selection (ms) | bubble (ms) | insertion (ms)".
              + Gọi bench([500, 1000, 2000]) và in từng dòng "<n> | <sel:.1f> | <bub:.1f> | <ins:.1f>".
          - Nếu choice == "4" (Thoát):
              + In "Tạm biệt!" và thoát vòng lặp (break).
          - Khác:
              + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.".
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Danh sách ban đầu (khóa so sánh `(giá, mã)`):
`[DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190)]`
*(Viết gọn theo mã: `104, 101, 107, 102, 110`.)*

### 3.1. Selection sort — Tổng: **10 phép so sánh**
- **Lượt `i = 0`** (so `j = 1..4` → **4** phép so sánh): nhỏ nhất là `101(690)` tại `j = 1` (lưu ý `102(690)` có mã lớn hơn nên không thay `min_idx`). Hoán đổi `0 ↔ 1` → `[101, 104, 107, 102, 110]`.
- **Lượt `i = 1`** (so `j = 2..4` → **3** phép so sánh): nhỏ nhất là `102(690)` tại `j = 3`. Hoán đổi `1 ↔ 3` → `[101, 102, 107, 104, 110]`.
- **Lượt `i = 2`** (so `j = 3..4` → **2** phép so sánh): nhỏ nhất là `107(890)` tại `j = 2`. Không cần hoán đổi → `[101, 102, 107, 104, 110]`.
- **Lượt `i = 3`** (so `j = 4` → **1** phép so sánh): `104(1290) < 110(2190)`. Không cần hoán đổi → `[101, 102, 107, 104, 110]`.
- **Tổng số phép so sánh:** `4 + 3 + 2 + 1 = 10`.

### 3.2. Bubble sort (có cờ dừng sớm) — Tổng: **9 phép so sánh**
- **Lượt 1 (`end = 4`, so `idx = 0..3` → 4 phép so sánh):**
  - `(104, 101)` đổi → `[101, 104, 107, 102, 110]`
  - `(104, 107)` đổi → `[101, 107, 104, 102, 110]`
  - `(104, 102)` đổi → `[101, 107, 102, 104, 110]`
  - `(104, 110)` giữ nguyên. Cờ `swapped = True`.
- **Lượt 2 (`end = 3`, so `idx = 0..2` → 3 phép so sánh):**
  - `(101, 107)` giữ nguyên; `(107, 102)` đổi → `[101, 102, 107, 104, 110]`; `(107, 104)` giữ nguyên. Cờ `swapped = True`.
- **Lượt 3 (`end = 2`, so `idx = 0..1` → 2 phép so sánh):**
  - `(101, 102)` giữ nguyên (`(690, "DMX101") <= (690, "DMX102")`); `(102, 107)` giữ nguyên. Cờ `swapped = False` → **Dừng sớm!**
- **Tổng số phép so sánh:** `4 + 3 + 2 = 9`.

### 3.3. Insertion sort — Tổng: **7 phép so sánh**
*(Đếm cả lần so sánh làm vòng lặp `while` dừng.)*
- **`i = 1` (chèn `101(690)`):** so với `104(1290)` (lớn hơn → dịch; **1** phép) → `[101, 104, 107, 102, 110]`.
- **`i = 2` (chèn `107(890)`):** so với `104(1290)` (dịch; **1**), so với `101(690)` (dừng; **2**) → `[101, 107, 104, 102, 110]`.
- **`i = 3` (chèn `102(690)`):** so với `104(1290)` (dịch; **1**), so với `107(890)` (dịch; **2**), so với `101(690)` (`(690,"DMX101") <= (690,"DMX102")` → dừng; **3**) → `[101, 102, 107, 104, 110]`.
- **`i = 4` (chèn `110(2190)`):** so với `104(1290)` (dừng ngay; **1**) → `[101, 102, 107, 104, 110]`.
- **Tổng số phép so sánh:** `1 + 2 + 3 + 1 = 7`.

**Đối chiếu:** Selection = **10**, Bubble = **9**, Insertion = **7** — khớp chính xác `[10, 9, 7]`.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 13.4 | 25.3 | 8.9 |
| 1000 | 51.5 | 102.8 | 38.7 |
| 2000 | 235.6 | 471.8 | 171.0 |

Phiên bản Python, máy đo: `Python 3.9.6`, `macOS (Apple Silicon arm64)`.

## 5. Nhận xét

- **Khi `n` gấp đôi, thời gian chạy mỗi thuật toán tăng bao nhiêu lần?**
  - Từ `500 → 1.000`: Selection tăng `51.5 / 13.4 ≈ 3.84` lần; Bubble tăng `102.8 / 25.3 ≈ 4.06` lần; Insertion tăng `38.7 / 8.9 ≈ 4.35` lần.
  - Từ `1.000 → 2.000`: Selection tăng `235.6 / 51.5 ≈ 4.57` lần; Bubble tăng `471.8 / 102.8 ≈ 4.59` lần; Insertion tăng `171.0 / 38.7 ≈ 4.42` lần.
  - Cả ba thuật toán đều có xu hướng tăng **xấp xỉ 4 lần** ($2^2 = 4$) mỗi khi kích thước dữ liệu `n` tăng gấp đôi, phù hợp đúng với lý thuyết độ phức tạp trung bình **$O(n^2)$** trên dữ liệu ngẫu nhiên. Trong cùng nhóm $O(n^2)$, **Insertion sort** nhanh nhất (chỉ dịch phần tử cần thiết và dừng vòng `while` sớm), **Selection sort** ở giữa (luôn so $n(n-1)/2$ lần nhưng rất ít phép hoán đổi), còn **Bubble sort** chậm nhất do hoán đổi liên tục các cặp kề nhau.
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**
  - **Không phụ thuộc phần cứng và môi trường:** Thời gian chạy (ms) thay đổi mạnh theo tốc độ CPU, bộ nhớ đệm, phiên bản Python, tiến trình chạy nền trên máy đo nên không thể so sánh công bằng giữa hai máy khác nhau hoặc hai lần chạy có tải khác nhau.
  - **Phản ánh trực tiếp bản chất thuật toán:** Số phép so sánh là đại lượng xác định (deterministic) hoàn toàn theo kích thước và trạng thái đầu vào (`n`, đã xếp / ngẫu nhiên / xếp ngược), giúp đánh giá chính xác bậc tăng trưởng (như `4.950` so với `99` trên dữ liệu đã xếp) và tái lập kết quả giống hệt nhau trên mọi máy tính.
