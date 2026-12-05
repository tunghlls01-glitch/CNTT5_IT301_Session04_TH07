"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def ask_amount():
    text = input("Số tiền đổi (đồng): ")
    try:
        return parse_amount(text)
    except ValueError:
        print("Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ")
        return None


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    lich_su = []

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                amount = ask_amount()
                if amount is None:
                    continue

                phuong_an = []
                for menh_gia, so_to in fewest_notes(amount):
                    phuong_an.append(f"{so_to} tờ {money(menh_gia)}")
                print(f"Đổi: {', '.join(phuong_an)}")
                lich_su.append(amount)

            case "2":
                print("1. Giải pháp 1  2. Giải pháp 2")
                giai_phap = input("Chọn giải pháp: ").strip()
                if giai_phap not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                amount = ask_amount()
                if amount is None:
                    continue
                if giai_phap == "1":
                    so_cach = count_ways_v1(amount)
                else:
                    so_cach = count_ways_v2(amount)
                print(f"Có {so_cach} cách đổi {money(amount)}.")

            case "3":
                if not lich_su:
                    print("Chưa có lượt đổi nào.")
                else:
                    for amount in lich_su:
                        print(f"Đã đổi: {money(amount)}")

            case "4":
                print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for amount, ms_v1, ms_v2 in benchmark(AMOUNTS):
                    print(f"{money(amount)} | {ms_v1:.1f} | {ms_v2:.2f}")

            case "5":
                print("Chúc mừng năm mới! Hẹn gặp lại.")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
