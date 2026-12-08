"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")

def show_menu_v2():
    print("1. Giải pháp 1  2. Giải pháp 2")



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    # raise NotImplementedError
    while True:
        show_menu()
        try:
            choose = int(input("Chọn chức năng (1-5):"))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue    
        match choose:
            case 1:
                try:
                    text_user = input("Mã người dùng: ").strip()
                    result = add_turn(turns, text_user)
                except ValueError as Demon:
                    print(f"Lỗi: {Demon}")
                    continue 
                print(f"Đã ghi lượt của {result:06d}. Tổng {len(turns)} lượt.")
            case 2:
                # pass 
                show_menu_v2()
                try:
                    choose_v2 = int(input("Chọn giải pháp: "))
                except ValueError:
                    print("Lựa chọn không hợp lệ.")
                    continue 
                match choose_v2:
                    case 1:
                        users = unique_v1(turns)
                        shown = ", ".join(f"{user:06d}" for user in users)
                        print(f"{len(users)} người chơi: {shown}")
                    case 2:
                        users = unique_v2(turns)
                        shown = ", ".join(f"{user:06d}" for user in users)
                        print(f"{len(users)} người chơi: {shown}")
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case 3:
                try:
                    text_user = input("Mã người dùng: ").strip()
                    result = count_turns(turns, text_user)
                except ValueError as Demon:
                    print(f"Lỗi: {Demon}")
                    continue 
                print(f"{text_user} đã lắc {result} lượt.")
                # pass 
            case 4:
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                rows = benchmark(SIZES)
                for r in rows:
                    print(f"{r[0]} | {r[1]} | {r[2]}")

                # pass 
            case 5:
                print("Đã khóa minigame. Tạm biệt!")
                # pass 
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        


if __name__ == "__main__":
    main()
