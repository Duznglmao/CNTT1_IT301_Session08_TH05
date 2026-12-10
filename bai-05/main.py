"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""

from thong_bao import bench_front, bench_index, latest, make_feed, notice_at, push

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                text = input("Số thông báo: ")
                try:
                    values = latest(feed, text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Số thông báo: {len(values)}")
                for index, value in enumerate(values, start=1):
                    print(f"{index}. {value}")
            case "2":
                text = input("Nội dung: ")
                try:
                    push(feed, text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Đã thêm. Có {feed.size} thông báo.")
            case "3":
                text = input("Thứ tự: ")
                try:
                    print(notice_at(feed, text))
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print("1. Thêm n phần tử vào đầu")
                print("2. Đọc 200 vị trí")
                pick = input("Chọn phép đo: ").strip()
                match pick:
                    case "1":
                        print("n | list (ms) | danh sách liên kết (ms)")
                        for n, ms_list, ms_feed in bench_front(FRONT_SIZES):
                            print(f"{n} | {ms_list:.2f} | {ms_feed:.2f}")
                    case "2":
                        print("n | list (ms) | danh sách liên kết (ms)")
                        for n, ms_list, ms_feed in bench_index(INDEX_SIZES):
                            print(f"{n} | {ms_list:.2f} | {ms_feed:.2f}")
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
