# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lộ trình** | `choice`: `"1"` (`str`) | In chuỗi lộ trình dạng `1. <điểm 1> -> 2. <điểm 2> -> ...` | **Bẫy 5 (Lộ trình rỗng):** Không báo lỗi; in `Lộ trình trống.` |
| **2. Chèn điểm dừng** | `choice`: `"2"` (`str`)<br>`pos`: vị trí `1 .. n + 1` (`str` -> `int`)<br>`name`: tên điểm dừng (`str`) | Dịch phải từ `pos - 1`, gán tên mới; in `Đã chèn vào vị trí <i> (dịch <k> điểm).` | **Bẫy 1 (Đầu/Cuối):** `pos = n + 1` dịch `0` điểm; `pos = 1` dịch `n` điểm.<br>**Bẫy 2 (Chiều dịch):** Dịch ngược từ cuối về `pos - 1` để không ghi đè.<br>**Bẫy 5 (Nhập sai):** Ngoài khoảng -> `Lỗi: Vị trí phải từ 1 đến <n + 1>`; không phải số nguyên -> `Lỗi: Vị trí phải là số nguyên`; tên trống -> `Lỗi: Tên điểm dừng không được để trống`. |
| **3. Xóa điểm dừng** | `choice`: `"3"` (`str`)<br>`pos`: vị trí `1 .. n` (`str` -> `int`) | Dịch trái từ `pos - 1`, cắt phần tử dư; in `Đã xóa <tên> (dịch <k> điểm).` | **Bẫy 1 (Cuối):** Xóa vị trí `n` dịch `0` điểm.<br>**Bẫy 2 (Chiều dịch):** Dịch xuôi từ `pos - 1` đến `n - 2` để không mất dữ liệu.<br>**Bẫy 5 (Nhập sai):** Lộ trình rỗng -> `Lỗi: Lộ trình đang rỗng`; ngoài khoảng -> `Lỗi: Vị trí phải từ 1 đến <n>`; không phải số nguyên -> `Lỗi: Vị trí phải là số nguyên`. |
| **4.1. Đảo ngược lộ trình** | `choice`: `"4"` (`str`)<br>`sub_choice`: `"1"` (`str`) | Đảo toàn bộ danh sách tại chỗ bằng 2 con trỏ; in số lần đổi chỗ. | **Bẫy 5 (Lộ trình rỗng / 1 điểm):** Không lỗi; đổi chỗ `0` lần. |
| **4.2. Bắt đầu từ điểm thứ k** | `choice`: `"4"` (`str`)<br>`sub_choice`: `"2"` (`str`)<br>`k`: vị trí bắt đầu `1 .. n` (`str` -> `int`) | Xoay tại chỗ bằng 3 lần đảo đoạn; in số lần đổi chỗ. | **Bẫy 3 (Biên):** `k = 1` giữ nguyên (`0` lần đổi chỗ); `k = n` đưa điểm cuối lên đầu.<br>**Bẫy 4 (200.000 điểm):** Chạy dưới 2 giây.<br>**Bẫy 5 (Nhập sai):** `k` không nguyên hoặc ngoài `1 .. n` -> báo lỗi tương ứng. |
| **5. Thoát & Điều hướng menu** | `choice`: `"5"` (`str`) hoặc chuỗi khác | Nhập `"5"` -> thoát vòng lặp an toàn. | **Bẫy 5 (Sai menu chính / phụ):** Báo lỗi lựa chọn không hợp lệ và quay lại menu. |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `route = make_route()` để lấy danh sách 5 điểm dừng ban đầu.
2. **Vòng lặp menu chính:**
   * Lượt đầu in menu chính `===== AHAMOVE - LỘ TRÌNH HÔM NAY =====` (mục 1–5); các lượt sau in `[menu chính]`.
   * Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   * **`choice == "1"`:** Nếu `route` rỗng thì in `Lộ trình trống.`, ngược lại in `1. <điểm 1> -> 2. <điểm 2> -> ...`.
   * **`choice == "2"`:** Nhập `pos` (kiểm tra số nguyên và phạm vi `1 .. len(route) + 1`), nhập `name` (kiểm tra `check_name(name)`), gọi `shifted = insert_stop(route, pos, name)` và in `Đã chèn vào vị trí <pos> (dịch <shifted> điểm).`.
   * **`choice == "3"`:** Nếu `route` rỗng thì báo lỗi; ngược lại nhập `pos` (kiểm tra số nguyên và phạm vi `1 .. len(route)`), gọi `removed_name, shifted = remove_stop(route, pos)` và in `Đã xóa <removed_name> (dịch <shifted> điểm).`.
   * **`choice == "4"`:** In menu phụ (`1. Đảo ngược  2. Bắt đầu từ điểm thứ k`), đọc `sub_choice`:
     * `"1"` -> gọi `swaps = reverse_route(route)` và in số lần đổi chỗ.
     * `"2"` -> nhập `k` (`1 .. len(route)`), gọi `swaps = rotate_route(route, k)` và in số lần đổi chỗ.
     * Khác `"1"`, `"2"` -> báo lỗi thao tác không hợp lệ.
   * **`choice == "5"`:** Thoát chương trình.
   * **Khác:** Báo lỗi lựa chọn chức năng không hợp lệ và lặp lại.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | `n` | `n - pos + 1` (với vị trí 1-based `pos`, `1 < pos <= n`) | `0` (`pos = n + 1`) | $O(n)$ |
| Xóa | `n - 1` | `n - pos` (với vị trí 1-based `pos`, `1 < pos < n`) | `0` (`pos = n`) | $O(n)$ |

## 4. Xoay bằng ba lần đảo

Với 5 điểm mẫu ban đầu và `k = 3` (`cut = k - 1 = 2`, chia đoạn `[0..1]` và `[2..4]`):
Danh sách ban đầu: `['Kho Quận 1', 'Chợ Bến Thành', 'Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền']`.

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | `['Chợ Bến Thành', 'Kho Quận 1', 'Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền']` |
| Đảo đoạn sau | `['Chợ Bến Thành', 'Kho Quận 1', 'Thảo Điền', 'Landmark 81', 'Nhà thờ Đức Bà']` |
| Đảo cả list | `['Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền', 'Kho Quận 1', 'Chợ Bến Thành']` |

Số lần đổi chỗ, bộ nhớ phụ:
* **Số lần đổi chỗ:** Mỗi lần đảo đoạn `[l, r]` thực hiện $\lfloor (r - l + 1) / 2 \rfloor$ lần hoán đổi. Với ví dụ trên (`n = 5`, `k = 3`), số lần đổi chỗ lần lượt là `1 + 1 + 2 = 4` lần (tổng quát với `n` phần tử và `cut > 0`, tổng số lần đổi chỗ là $\lfloor \text{cut}/2 \rfloor + \lfloor (n - \text{cut})/2 \rfloor + \lfloor n/2 \rfloor \le n$, độ phức tạp $O(n)$).
* **Bộ nhớ phụ:** Chỉ dùng $O(1)$ bộ nhớ phụ (các biến chỉ số `left`, `right`, `cut` và biến đếm), thao tác trực tiếp tại chỗ trên list hiện có; tiết kiệm hơn cách cắt lát `route[k-1:] + route[:k-1]` vốn tạo thêm các list trung gian tốn bộ nhớ phụ $O(n)$.