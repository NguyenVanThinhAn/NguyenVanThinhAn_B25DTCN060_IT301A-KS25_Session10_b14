"""Tìm đỉnh số đơn trong từng khung k phút để điều phối nhân sự kho Tiki."""


from collections import deque


def window_max_v1(orders, k):
    """List: phần tử thứ s là số đơn lớn nhất trong các phút s đến s + k - 1; k <= 0 hoặc k > len(orders) trả list rỗng."""
    # Ý tưởng: lặp qua từng khung k phút, duyệt các phần tử trong khung để tìm số lớn nhất rồi thêm vào mảng kết quả.
    # Độ phức tạp: thời gian O(n * k), bộ nhớ phụ ngoài kết quả O(1).
    if k <= 0 or k > len(orders):
        return []

    result = []
    for start in range(len(orders) - k + 1):
        current_max = orders[start]
        for i in range(start + 1, start + k):
            if orders[i] > current_max:
                current_max = orders[i]
        result.append(current_max)
    return result


def window_max_v2(orders, k):
    """Cùng kết quả với window_max_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: sliding window dùng deque đơn điệu giảm lưu chỉ số; khi gặp giá trị mới >= cuối deque thì loại bỏ các giá trị cũ ở cuối, đồng thời bỏ đầu deque nếu đã ra ngoài khung k phút.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(k).
    if k <= 0 or k > len(orders):
        return []

    window = deque()
    result = []
    for i in range(len(orders)):
        while window and orders[window[-1]] <= orders[i]:
            window.pop()
        window.append(i)

        if window[0] <= i - k:
            window.popleft()

        if i >= k - 1:
            result.append(orders[window[0]])
    return result


def peak_message(orders, k):
    """Thông báo cho trưởng kho, dùng giải pháp đã chọn."""
    # Ý tưởng: kiểm tra k hợp lệ rồi gọi window_max_v2 (O(n)) để tìm đỉnh cao nhất (ưu tiên khung sớm nhất) và đỉnh thấp nhất.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n).
    if k <= 0:
        return "Độ dài khung phải lớn hơn 0."
    if k > len(orders):
        return f"Chưa đủ dữ liệu cho khung {k} phút."

    peaks = window_max_v2(orders, k)
    max_peak = peaks[0]
    max_start = 0
    min_peak = peaks[0]
    for i in range(1, len(peaks)):
        if peaks[i] > max_peak:
            max_peak = peaks[i]
            max_start = i
        if peaks[i] < min_peak:
            min_peak = peaks[i]

    return f"Khung {k} phút: đỉnh cao nhất {max_peak} đơn (khung bắt đầu phút {max_start}), đỉnh thấp nhất {min_peak} đơn."


if __name__ == "__main__":
    minutes = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]
    print(window_max_v2(minutes, 3))
    print(peak_message(minutes, 3))
    print(peak_message(minutes, 1))
    print(peak_message(minutes, 11))
    print(peak_message(minutes, 0))
    day = [(m * 37) % 211 for m in range(24 * 60 * 30)]
    print(peak_message(day, 600))
