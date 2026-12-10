# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem k thông báo mới nhất — `latest(feed, k_text)` | `k_text` chuỗi người dùng gõ | `Số thông báo: <số thực in>` rồi các dòng đánh số từ 1, thông báo mới nhất trước; `k` lớn hơn `size` thì in hết | `k` = 0, âm, chữ → `Lỗi: Số thông báo phải là số nguyên dương`; bảng rỗng → `Số thông báo: 0`, không in dòng nào |
| 2. Thêm thông báo — `push(feed, text)` | `text` chuỗi 1–60 ký tự sau khi bỏ khoảng trắng hai đầu | `Đã thêm. Có <size> thông báo.` | Trống hoặc dài hơn 60 ký tự → `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| 3. Xem thông báo thứ i — `notice_at(feed, i_text)` | `i_text` chuỗi, đếm từ 1, mới nhất là 1 | In đúng nội dung thông báo thứ i | Ngoài 1..`size` hoặc không phải số → `Lỗi: Thứ tự phải từ 1 đến <size>` |
| 4. Đo so sánh với list — `bench_front` / `bench_index` | Chọn phép đo trong menu phụ: thêm vào đầu hoặc đọc theo vị trí | In dòng tiêu đề `n \| list (ms) \| danh sách liên kết (ms)` rồi từng dòng `n \| ms \| ms` | Lựa chọn khác 1, 2 → `Lựa chọn không hợp lệ.` và về menu chính |
| 5. Thoát | — | `Cảm ơn bạn đã mua sắm trên Tiki!` | Menu chính nhập khác 1–5 → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Riêng lớp `NoticeFeed.get(index)` (chỉ số từ 0): ngoài 0..`size`-1 báo `IndexError("Chỉ số ngoài phạm vi")`; `add_first` không bao giờ lỗi.

## 2. Luồng chương trình

1. `feed = make_feed()` — bảng mẫu 5 thông báo, thông báo mới nhất đứng đầu.
2. Lặp: in menu chính, đọc **một** dòng lựa chọn.
3. `match` lựa chọn:
   - `"1"`: đọc `k`, gọi `latest`; `ValueError` → `Lỗi: <thông báo>` rồi quay lại menu; hợp lệ → in `Số thông báo: <len>` và các dòng đánh số.
   - `"2"`: đọc nội dung, gọi `push`; `ValueError` → in `Lỗi: ...`; hợp lệ → in `Đã thêm. Có <size> thông báo.`
   - `"3"`: đọc `i`, gọi `notice_at`; lỗi in `Lỗi: ...`, hợp lệ in nội dung.
   - `"4"`: in menu phụ, đọc **một** dòng; `"1"` → `bench_front(10000, 20000, 40000)`, `"2"` → `bench_index(2000, 4000, 8000, probes=200)`, mỗi bộ ba in một dòng `n \| ms \| ms`; khác → `Lựa chọn không hợp lệ.` rồi về menu chính.
   - `"5"`: in lời cảm ơn, `return`.
   - Khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
4. Không thao tác nào làm dừng chương trình; mỗi nhánh đọc đúng số dòng cần thiết.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n): `insert(0, ...)` phải dời toàn bộ n phần tử sang phải một ô | O(1): tạo node mới trỏ vào `head` cũ, đổi `head`, tăng `size` | List lưu các phần tử liền nhau nên chèn đầu là dịch chỗ; danh sách liên kết chỉ đổi một con trỏ |
| Đọc vị trí i | O(1): tính địa chỉ ô thứ i trực tiếp | O(i): đi i bước từ `head` theo `next` mới tới node thứ i | List có chỉ số; danh sách liên kết không biết trước địa chỉ node i |

Thêm n phần tử vào đầu liên tiếp: list tốn Σ i ≈ n²/2 phép dời → O(n²); danh sách liên kết tốn n phép → O(n).

## 4. Số đo trên máy bạn

Python 3.14.10, laptop i5-13420H (Intel UHD), Linux; lặp 3 lần, số dưới đây là lần thứ 3 (hai lần sau chênh dưới 5%; lần đầu chậm hơn chút do khởi động).

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm n thông báo vào đầu | 10.000 | 12,66 | 1,96 |
| | 20.000 | 52,54 | 5,11 |
| | 40.000 | 211,34 | 11,25 |
| Đọc 200 vị trí rải đều | 2.000 | 0,01 | 4,93 |
| | 4.000 | 0,01 | 10,44 |
| | 8.000 | 0,01 | 21,50 |

Khi n gấp đôi:

- Thêm vào đầu: list tăng ×4,1 rồi ×4,0 — đúng bậc hai O(n²) vì mỗi lần chèn đầu là một lần dời chỗ. Danh sách liên kết tăng ×2,6 rồi ×2,2 — đúng tuyến tính O(n) (hệ số dao động do đo 10–40 ms còn phụ thuộc bộ nhớ đệm).
- Đọc theo vị trí: list giữ nguyên 0,01 ms — đúng O(1). Danh sách liên kết tăng ×2,1 rồi ×2,1 — đúng tuyến tính theo n vì mỗi lần đọc phải đi từ `head` tới vị trí i.

## 5. Kết luận

- **Màn hình bảng thông báo** (mở app là tải, mỗi thay đổi đơn lại thêm thông báo, hàng chục nghìn thông báo): dùng **danh sách liên kết**. 40.000 lần thêm vào đầu chỉ 11,25 ms so với 211,34 ms của list — nhanh gấp ~19 lần, và khi số thông báo tăng gấp đôi, thời gian chỉ tăng gấp đôi nhờ O(1) mỗi lần thêm.
- **Màn hình "xem thông báo thứ i"**: về lý thuyết list thắng tuyệt đối (0,01 ms so với 4,9–21,5 ms) vì truy cập theo chỉ số O(1). Tuy nhiên với bảng thông báo, thao tác này thưa (người dùng mở một thông báo để đọc) và ngay cả 200 lần đọc trên bảng 8.000 thông báo cũng chỉ 21,5 ms — không cảm nhận được. Nên giữ một cấu trúc duy nhất là danh sách liên kết cho ràng buộc của bài là hợp lý; nếu sau này có màn hình duyệt theo thứ tự sâu liên tục thì mới tách riêng một list lưu song song.
