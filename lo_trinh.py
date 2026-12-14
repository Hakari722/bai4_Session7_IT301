"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    n = len(route)
    max_pos = n + 1
    if isinstance(pos, bool) or not isinstance(pos, int) or pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")

    clean_name = check_name(name)
    target_idx = pos - 1

    # Thêm một ô tạm ở cuối rồi dịch ngược từ cuối về vị trí cần chèn
    route.append(None)
    shifts = 0
    for idx in range(n, target_idx, -1):
        route[idx] = route[idx - 1]
        shifts += 1

    route[target_idx] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    n = len(route)
    if n == 0 or isinstance(pos, bool) or not isinstance(pos, int) or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    # Dịch xuôi từ vị trí xóa lên trước, sau đó bỏ ô dư cuối cùng bằng pop()
    shifts = 0
    for idx in range(target_idx, n - 1):
        route[idx] = route[idx + 1]
        shifts += 1

    route.pop()
    return removed_name, shifts


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    n = len(route)
    if n == 0 or i < 0 or j < 0 or i >= n or j >= n or i >= j:
        return 0

    left = i
    right = j
    swaps = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    n = len(route)
    if n == 0 or isinstance(k, bool) or not isinstance(k, int) or k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if n == 1 or k == 1:
        return 0

    cut = k - 1
    swaps_first = reverse_range(route, 0, cut - 1)
    swaps_second = reverse_range(route, cut, n - 1)
    swaps_all = reverse_range(route, 0, n - 1)
    return swaps_first + swaps_second + swaps_all