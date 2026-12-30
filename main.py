"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> "17h-19h" (giờ đầu và giờ cuối của khung)."""
    return "%dh-%dh" % (start, start + k - 1)


def read_window_size(total_hours):
    """Đọc và kiểm tra số giờ của khung từ bàn phím; trả về int hoặc None nếu nhập sai."""
    raw_input = input("Số giờ của khung: ")
    try:
        return check_window(raw_input, total_hours)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return None


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    trips = make_trips()
    total_hours = len(trips)

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            # In số chuyến theo từng giờ từ 0h đến (n - 1)h
            for hour, trip_count in enumerate(trips):
                print(f"{hour}h: {trip_count} chuyến")
            print(f"Có {total_hours} giờ")

        elif choice == "2":
            # Tìm khung k giờ có tổng số chuyến lớn nhất
            window_size = read_window_size(total_hours)
            if window_size is not None:
                start_hour, total_trips = busiest(trips, window_size)
                print(f"Đông nhất: {span(start_hour, window_size)}, {total_trips} chuyến")

        elif choice == "3":
            # Tìm khung k giờ có tổng số chuyến nhỏ nhất
            window_size = read_window_size(total_hours)
            if window_size is not None:
                start_hour, total_trips = quietest(trips, window_size)
                print(f"Vắng nhất: {span(start_hour, window_size)}, {total_trips} chuyến")

        elif choice == "4":
            # Tính và in trung bình trượt k giờ với 1 chữ số thập phân
            window_size = read_window_size(total_hours)
            if window_size is not None:
                averages = moving_average(trips, window_size)
                formatted_values = " ".join(f"{avg:.1f}" for avg in averages)
                print(f"Trung bình trượt {window_size} giờ ({len(averages)} khung): {formatted_values}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
