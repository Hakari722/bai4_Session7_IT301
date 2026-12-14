"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    if not raw:
        raise ValueError("Vị trí phải là số nguyên")
    if raw[0] in "+-":
        if len(raw) == 1 or not raw[1:].isdigit():
            raise ValueError("Vị trí phải là số nguyên")
    elif not raw.isdigit():
        raise ValueError("Vị trí phải là số nguyên")
    return int(raw)


def show_route(route):
    """In danh sách điểm dừng hiện tại."""
    if not route:
        print("Lộ trình trống.")
        return
    formatted = " -> ".join(f"{idx}. {stop}" for idx, stop in enumerate(route, start=1))
    print(formatted)


def arrange_route(route):
    """Xử lý menu phụ chức năng 4: 1 đảo ngược, 2 bắt đầu từ điểm thứ k."""
    print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")
    elif sub_choice == "2":
        if not route:
            raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")
        k = read_pos("Bắt đầu từ điểm thứ k: ")
        swaps = rotate_route(route, k)
        print(f"Đã xoay lộ trình bắt đầu từ điểm {k} (đổi chỗ {swaps} lần).")
    else:
        raise ValueError("Lựa chọn thao tác không hợp lệ")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_route(route)
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                if not route:
                    raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifts} điểm).")
            elif choice == "4":
                arrange_route(route)
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lỗi: Lựa chọn chức năng không hợp lệ")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()