# Phân tích và thiết kế: đỉnh số đơn theo khung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_max_v1(orders, k)` | orders (list[int]), k (int) | List đỉnh từng khung k phút theo thứ tự | k <= 0 hoặc k > len(orders) hoặc orders rỗng trả về [] |
| `window_max_v2(orders, k)` | orders (list[int]), k (int) | List đỉnh từng khung k phút theo thứ tự | k <= 0 hoặc k > len(orders) hoặc orders rỗng trả về [] |
| `peak_message(orders, k)` | orders (list[int]), k (int) | Khung <k> phút: đỉnh cao nhất <max> đơn (khung bắt đầu phút <idx>), đỉnh thấp nhất <min> đơn. | k <= 0: Độ dài khung phải lớn hơn 0.; k > len(orders) hoặc orders rỗng: Chưa đủ dữ liệu cho khung <k> phút. |

## 2. Giải pháp 1

Ý tưởng: Duyệt từng khung k phút liên tiếp bắt đầu từ start = 0 đến len(orders) - k. Với mỗi khung, dùng vòng lặp duyệt qua k phần tử bên trong để tìm giá trị lớn nhất rồi thêm vào list kết quả mới, không làm thay đổi list đầu vào.

Minh họa trên ví dụ ở mục 1:
Với [12, 30, 25, 8, 41, 19, 7, 33, 33, 10], k = 3:
- Khung 0 [12, 30, 25] -> 30; Khung 1 [30, 25, 8] -> 30; Khung 2 [25, 8, 41] -> 41; ... -> [30, 30, 41, 41, 41, 33, 33, 33].

Mã giả:
nếu k <= 0 hoặc k > len(orders): trả về []
result = []
với start từ 0 đến len(orders) - k:
  current_max = orders[start]
  với i từ start + 1 đến start + k - 1:
    nếu orders[i] > current_max: current_max = orders[i]
  thêm current_max vào result
trả về result

## 3. Giải pháp 2

Ý tưởng: Dùng kỹ thuật Sliding Window kết hợp deque lưu chỉ số các phút ứng viên có số đơn giảm dần. Khi xét phút i mới, loại hết các chỉ số ở cuối deque có số đơn nhỏ hơn hoặc bằng orders[i] (vì orders[i] vừa lớn hơn hoặc bằng lại vừa mới hơn nên các ứng viên cũ hơn đó không bao giờ trở thành đỉnh nữa); đồng thời bỏ chỉ số đầu deque nếu đã trượt khỏi khung k phút, nên phần tử đầu deque luôn là đỉnh của khung hiện tại.

Minh họa trên ví dụ ở mục 1:
Ví dụ khi deque đang giữ [4(41), 5(19), 6(7)] và đến phút 7 gặp 33: 7 <= 33 và 19 <= 33 bị loại khỏi cuối deque; 4(41) hết hạn khỏi khung [5..7] bị loại khỏi đầu deque, chỉ còn [7(33)] làm đỉnh khung 5.

Mã giả:
nếu k <= 0 hoặc k > len(orders): trả về []
window = deque(); result = []
với i từ 0 đến len(orders) - 1:
  khi window khác rỗng và orders[window[-1]] <= orders[i]: window.pop()
  window.append(i)
  nếu window[0] <= i - k: window.popleft()
  nếu i >= k - 1: thêm orders[window[0]] vào result
trả về result

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| n = 43.200, k = 60 | 0.1721 | 0.0153 | 2.545.319 | 171.964 |
| n = 43.200, k = 300 | 0.8414 | 0.0157 | 12.827.399 | 172.575 |
| n = 43.200, k = 600 | 1.6187 | 0.0158 | 25.517.999 | 172.575 |

Phiên bản Python và máy đo: Python 3.14.5, macOS (Darwin x86_64).

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n * k) | O(n) |
| Bộ nhớ phụ (Big-O) | O(1) ngoài mảng kết quả | O(k) cho deque |
| Kết quả đo | Tăng tuyến tính theo k (0.17s -> 0.84s -> 1.62s) | Gần như không đổi theo k (~0.015s) |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu, cài đặt trực tiếp bằng 2 vòng lặp | Cần hiểu quy luật hàng đợi đơn điệu giảm |
| Phù hợp với bối cảnh | Chậm khi khung dài (k = 600 mất ~1.62s) | Rất phù hợp, xử lý 43.200 phút khung 600 chỉ ~0.016s |

Giải pháp được chọn và lý do: Chọn Giải pháp 2 (window_max_v2 dùng Sliding Window + deque đơn điệu giảm) cho peak_message vì đạt thời gian O(n) bất kể độ lớn của k, chạy 43.200 phút với khung 600 phút chỉ mất ~0.0158 giây (nhanh hơn khoảng 100 lần so với Giải pháp 1 và xa dưới ngưỡng 2 giây của đề).

## 6. Chạy tay

| Phút | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 0 (12) | Chưa đủ khung 3 | window = [0(12)] |
| 1 (30) | Chưa đủ khung 3 | 12 <= 30 bỏ 0 -> window = [1(30)] |
| 2 (25) | Khung 0 [12, 30, 25] -> đỉnh 30 | 30 > 25 -> window = [1(30), 2(25)] -> đỉnh 30 |
| 3 (8) | Khung 1 [30, 25, 8] -> đỉnh 30 | 25 > 8 -> window = [1(30), 2(25), 3(8)] -> đỉnh 30 |
| 4 (41) | Khung 2 [25, 8, 41] -> đỉnh 41 | 8, 25, 30 <= 41 bị loại -> window = [4(41)] -> đỉnh 41 |
| 5 (19) | Khung 3 [8, 41, 19] -> đỉnh 41 | 41 > 19 -> window = [4(41), 5(19)] -> đỉnh 41 |
| 6 (7) | Khung 4 [41, 19, 7] -> đỉnh 41 | 19 > 7 -> window = [4(41), 5(19), 6(7)] -> đỉnh 41 |
| 7 (33) | Khung 5 [19, 7, 33] -> đỉnh 33 | 7, 19 <= 33 bị loại; 4 hết hạn rời đầu -> window = [7(33)] -> đỉnh 33 |
| 8 (33) | Khung 6 [7, 33, 33] -> đỉnh 33 | 33 <= 33 bỏ 7 -> window = [8(33)] -> đỉnh 33 |
| 9 (10) | Khung 7 [33, 33, 10] -> đỉnh 33 | 33 > 10 -> window = [8(33), 9(10)] -> đỉnh 33 |

Số phép so sánh: giải pháp 1 là 16 phép so sánh giá trị (8 khung x 2 phép so sánh mỗi khung), giải pháp 2 là 13 phép so sánh giá trị trong vòng while.
