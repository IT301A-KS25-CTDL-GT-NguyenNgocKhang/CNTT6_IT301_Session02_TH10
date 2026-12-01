"""Nghiên cứu mở rộng: đo thời gian sorted() trên 200.000 số và minh họa tính ổn định.

Chạy: python nghien_cuu.py
"""
import random
import timeit

N = 200_000
NUMBER = 3


def make_data():
    """Tạo 4 mảng 200.000 phần tử theo các trạng thái khác nhau."""
    rng = random.Random(42)
    base = [rng.randrange(1_000_000) for _ in range(N)]

    random_data = base[:]
    sorted_data = sorted(base)
    reversed_data = sorted(base, reverse=True)

    # Đã xếp nhưng đảo 1% số cặp phần tử để phá thứ tự cục bộ
    mostly_sorted = sorted(base)
    for _ in range(N // 100):
        i = rng.randrange(N)
        j = rng.randrange(N)
        mostly_sorted[i], mostly_sorted[j] = mostly_sorted[j], mostly_sorted[i]

    return [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Đã xếp, đảo 1%", mostly_sorted),
    ]


def measure():
    """Đo sorted() (ms) cho từng mảng; trả về list (tên, ms)."""
    results = []
    for name, data in make_data():
        seconds = timeit.timeit(lambda: sorted(data), number=NUMBER)
        results.append((name, seconds / NUMBER * 1000))
    return results


def show_stability():
    """Minh họa: sorted() giữ nguyên thứ tự ban đầu của người chơi bằng điểm."""
    players = [["ShadowFox", 2350], ["KiraVN", 2350], ["Tí Nị", 2100]]
    ranked = sorted(players, key=lambda p: -p[1])
    print("Trước khi xếp:", players)
    print("Sau khi xếp:  ", ranked)
    print("Hai người bằng 2350 điểm giữ nguyên thứ tự ShadowFox trước KiraVN.")


if __name__ == "__main__":
    print(f"n = {N}, mỗi mảng đo {NUMBER} lần rồi lấy trung bình")
    print("Trạng thái dữ liệu | sorted (ms)")
    for name, ms in measure():
        print(f"{name} | {ms:.2f}")
    print()
    show_stability()
