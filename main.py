from tong_dai import make_queue, incoming, answer, waiting


def show_menu():
    print("\n===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            if queue.is_empty():
                print("Không có cuộc gọi đang chờ.")
            else:
                i = 1
                for call in waiting(queue):
                    print(f"{i}. {call[0]} | {call[1]}")
                    i += 1
                print(f"Đang chờ: {queue.size()} cuộc gọi")
        elif choice == "2":
            try:
                call = incoming(queue, input("Số điện thoại: "))
                print(f"Đã xếp {call[0]} ({call[1]}), vị trí {queue.size()}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                call = answer(queue)
                print(f"Đang nghe {call[0]} ({call[1]}).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                call = queue.peek()
                print(f"Tiếp theo: {call[0]} ({call[1]})")
            except IndexError:
                print("Không có cuộc gọi đang chờ.")
        elif choice == "5":
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
