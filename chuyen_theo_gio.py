"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ, mỗi bước thêm một giờ và bỏ một giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày (phần tử đầu là giờ 0, phần tử cuối là giờ 23)."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Số giờ của khung là số nguyên từ 1 đến hours; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tổng số chuyến của mọi khung k giờ liên tiếp (phần tử s là khung bắt đầu ở giờ s), tính bằng cửa sổ trượt. k không hợp lệ trả list rỗng."""
    total_hours = len(trips)
    # Kiểm tra k hợp lệ: phải nằm trong đoạn [1, total_hours]
    if k <= 0 or k > total_hours:
        return []

    # Tính tổng của khung đầu tiên (từ giờ 0 đến giờ k - 1)
    current_sum = sum(trips[:k])
    sums = [current_sum]

    # Trượt cửa sổ sang phải: mỗi bước cộng giờ mới vào và trừ giờ cũ vừa ra khỏi khung
    for end_hour in range(k, total_hours):
        current_sum += trips[end_hour] - trips[end_hour - k]
        sums.append(current_sum)

    return sums


def busiest(trips, k):
    """Khung k giờ đông nhất: trả (giờ bắt đầu, tổng số chuyến); nhiều khung bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_total = sums[0]

    # Dùng dấu '>' (nghiêm ngặt) để khi tổng bằng nhau vẫn giữ khung sớm hơn
    for start_hour in range(1, len(sums)):
        if sums[start_hour] > best_total:
            best_total = sums[start_hour]
            best_start = start_hour

    return (best_start, best_total)


def quietest(trips, k):
    """Khung k giờ vắng nhất: trả (giờ bắt đầu, tổng số chuyến); bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_total = sums[0]

    # Dùng dấu '<' (nghiêm ngặt) để khi tổng bằng nhau vẫn giữ khung sớm hơn
    for start_hour in range(1, len(sums)):
        if sums[start_hour] < best_total:
            best_total = sums[start_hour]
            best_start = start_hour

    return (best_start, best_total)


def moving_average(trips, k):
    """Trung bình trượt k giờ: list số thực làm tròn 1 chữ số thập phân, mỗi phần tử ứng với một khung."""
    sums = window_sums(trips, k)
    return [round(window_total / k, 1) for window_total in sums]
