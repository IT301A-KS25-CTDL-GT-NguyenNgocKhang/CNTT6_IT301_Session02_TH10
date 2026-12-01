"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    raw_k = input("Nhập k: ").strip()
    try:
        k = int(raw_k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    top_list = top_fast(players, k)
    for hang, item in enumerate(top_list, start=1):
        print(f"{hang}. {item[0]} - {item[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name_text = input("Tên người chơi: ")
    delta_text = input("Điểm trận: ")

    try:
        updated_player = apply_match(players, name_text, delta_text)
        new_rank = rank_fast(players, updated_player[0])
        print(f"{updated_player[0]} có {updated_player[1]} điểm, hạng {new_rank}/{len(players)}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    results = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    for n, ms_slow, ms_fast in results:
        print(f"{n} | {ms_slow:.2f} | {ms_fast:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()

    while True:
        show_menu()
        choice = input("Chọn: ").strip()

        if choice == "1":
            top_menu(players)

        elif choice == "2":
            match_menu(players)

        elif choice == "3":
            name_text = input("Tên người chơi: ")
            player = find_player(players, name_text)
            if player is None:
                clean_name = str(name_text).strip()
                print(f"Không có người chơi {clean_name}")
            else:
                rank = rank_fast(players, player[0])
                print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()