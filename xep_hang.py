"""Nghiệp vụ bảng xếp hạng mùa giải của giải đấu Liên Quân Mobile do Garena tổ chức.

Mỗi người chơi là một list: [tên trong game, điểm xếp hạng]. Tên không trùng nhau (không phân biệt hoa thường).
Bảng xếp hạng: điểm cao trước; bằng điểm thì ai đứng trước trong danh sách đăng ký xếp trước.
"""
import timeit

SAMPLE_PLAYERS = [
    ["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350],
    ["MèoMun", 1520], ["Tí Nị", 2100], ["Zed99", 1980],
]


def make_players():
    """Có sẵn. Trả về bản sao danh sách đăng ký mẫu."""
    return [p[:] for p in SAMPLE_PLAYERS]


def make_big_players(n):
    """Có sẵn. Danh sách giả lập n người chơi, nhiều người bằng điểm."""
    return [[f"P{k:06d}", 1000 + (k * 7919) % 1500] for k in range(n)]


def top_slow(players, k):
    """Có sẵn. Bản cũ, KHÔNG sửa. List k người đứng đầu bảng xếp hạng (ít hơn k thì trả tất cả); không làm đổi players."""
    pool = players[:]
    result = []
    while pool and len(result) < k:
        best = 0
        for i in range(1, len(pool)):
            if pool[i][1] > pool[best][1]:
                best = i
        result.append(pool.pop(best))
    return result


def rank_slow(players, name):
    """Có sẵn. Bản cũ, KHÔNG sửa. Hạng (đếm từ 1) của người chơi có tên name hoặc None."""
    ranked = top_slow(players, len(players))
    for i, p in enumerate(ranked):
        if p[0].lower() == name.strip().lower():
            return i + 1
    return None


def top_fast(players, k):
    """Cùng kết quả với top_slow; không gọi bản cũ; 200.000 người chơi trong 2 giây."""
    if k <= 0 or not players:
        return []

    ranked = sorted(players, key=lambda p: -p[1])
    return ranked[:k]


def rank_fast(players, name):
    """Cùng kết quả với rank_slow; không gọi bản cũ, không sắp xếp; một lượt duyệt sau khi biết điểm của người cần tìm."""
    target = find_player(players, name)
    if target is None:
        return None

    target_score = target[1]
    clean_name = str(name).strip().lower()
    higher_count = 0
    found_self = False

    for p in players:
        if p[1] > target_score:
            higher_count += 1
        elif p[1] == target_score:
            if str(p[0]).strip().lower() == clean_name:
                found_self = True
            elif not found_self:
                higher_count += 1

    return higher_count + 1


def find_player(players, name):
    """Người chơi có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu) hoặc None."""
    clean_name = str(name).strip().lower()
    for p in players:
        if str(p[0]).strip().lower() == clean_name:
            return p
    return None


def apply_match(players, name, delta_text):
    """Cộng điểm trận (có thể âm) cho người chơi; điểm không xuống dưới 0. Trả về người chơi. Lỗi (bảng giữ nguyên):
    "Không có người chơi <tên>", "Điểm trận phải là số nguyên từ -100 đến 100"."""
    clean_display_name = str(name).strip()
    player = find_player(players, clean_display_name)
    if player is None:
        raise ValueError("Không có người chơi " + clean_display_name)

    raw_delta = str(delta_text).strip()
    try:
        delta = int(raw_delta)
    except ValueError:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    if delta < -100 or delta > 100:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    player[1] = max(0, player[1] + delta)
    return player


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_players(n), tra hạng của người cuối danh sách:
    đo bằng timeit một lần rank_slow và rank_fast (ms). Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    results = []

    for n in sizes:
        data = make_big_players(n)
        last_name = data[-1][0]

        sec_slow = timeit.timeit(lambda: rank_slow(data, last_name), number=number)
        ms_slow = (sec_slow / number) * 1000

        sec_fast = timeit.timeit(lambda: rank_fast(data, last_name), number=number)
        ms_fast = (sec_fast / number) * 1000

        results.append((n, ms_slow, ms_fast))

    return results