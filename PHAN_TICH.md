
# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| **1. Xem top k** | Số lượng `k` (`str`, ép sang `int` dương). | Danh sách tối đa `k` người đứng đầu: `<hạng>. <tên> - <điểm> điểm` (nếu `k` lớn hơn số người chơi thì in tất cả). | Nhập `k` không phải số nguyên, `k <= 0`: `Lỗi: Số người phải là số nguyên dương` |
| **2. Cập nhật điểm** | Tên người chơi (`str`) và điểm trận (`str`, ép sang `int` trong `[-100, 100]`). | `<Tên> có <điểm_mới> điểm, hạng <h>/<n>.`; điểm mới không xuống dưới `0`. | Tên không tồn tại: `Lỗi: Không có người chơi <Tên>`<br>Điểm sai định dạng hoặc ngoài `[-100, 100]`: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` |
| **3. Tra cứu hạng** | Tên người chơi (`str`, không phân biệt hoa/thường, bỏ khoảng trắng hai đầu). | `Hạng của <Tên>: <h>/<n> (<điểm> điểm).` | Tên không tồn tại: `Không có người chơi <Tên>` (không có tiền tố `Lỗi: `) |
| **4. Đo hiệu năng** | Không cần nhập thêm; tự đo với `n = 500, 1.000, 2.000`. | Bảng 3 cột `n`, bản cũ (ms), bản mới (ms) với 3 mốc `n`. | Lựa chọn menu chính ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích bản cũ

| Hàm      | Việc làm | Số bước theo n | Big-O |
| --------- | ---------- | ----------------- | ----- |
| top_slow  | Lặp tối đa `k` lượt; mỗi lượt quét toàn bộ `pool` còn lại để chọn người có điểm cao nhất rồi `pop` khỏi `pool`. Khi bằng điểm, người xuất hiện trước được chọn vì chỉ đổi `best` khi gặp điểm lớn hơn. | `n + (n-1) + ... + (n-k+1) = k(2n-k+1)/2` phép so sánh; khi `k = n` là `n(n-1)/2`. | `O(k·n)`, xấu nhất `O(n²)` khi `k = n`. |
| rank_slow | Gọi `top_slow(players, len(players))` để sắp xếp toàn bộ bảng, sau đó duyệt tuyến tính để tìm vị trí của người chơi. | `n(n-1)/2` phép so sánh để sắp xếp + tối đa `n` bước tìm kiếm. | `O(n²)`. |

## 3. Thiết kế bản mới; bằng điểm

- **Thiết kế `top_fast(players, k)`:** sao chép danh sách rồi dùng `sorted(players, key=lambda p: -p[1])[:k]`. Thuật toán sắp xếp của Python là Timsort, độ phức tạp `O(n log n)`, không làm thay đổi danh sách gốc. Nếu `k <= 0` hoặc danh sách rỗng thì trả về `[]`.
- **Thiết kế `rank_fast(players, name)`:** không sắp xếp, độ phức tạp `O(n)`. Trước hết dùng `find_player` (chuẩn hóa tên bằng `strip().lower()`) để lấy điểm `target_score`; sau đó duyệt đúng một vòng qua danh sách đăng ký, đếm số người có điểm lớn hơn `target_score` hoặc bằng điểm nhưng đứng trước người cần tra trong danh sách gốc, rồi trả về `higher_count + 1`.
- **Quy tắc bằng điểm:** điểm cao xếp trước; bằng điểm thì người đứng trước trong danh sách đăng ký gốc xếp trước. `sorted()` của Python là sắp xếp ổn định (stable) nên giữ nguyên thứ tự tương đối của các phần tử bằng điểm; `rank_fast` chỉ cộng thêm những người bằng điểm nằm trước người cần tra, không cộng những người bằng điểm nằm sau.

## 4. Big-O và số đo

Phiên bản Python, máy đo: Python 3.12.10 – Intel Core i5-5200U @ 2.20GHz (2 nhân, 4 luồng), RAM 8 GB, Windows 10 (64-bit).

| n     | Bản cũ (ms) | Bản mới (ms) |
| ----- | ------------- | -------------- |
| 500   | 13.18         | 0.12           |
| 1.000 | 71.72         | 0.25           |
| 2.000 | 293.83        | 0.94           |

Số đo là trung vị của 5 lần chạy chức năng 4 trên máy nêu trên. Khi `n` tăng gấp đôi, bản cũ tăng khoảng 4–5 lần theo `O(n²)`, còn bản mới tăng gần tuyến tính theo `O(n)` và vẫn rất nhỏ ở các mốc này; số đo thực tế có thể dao động giữa các lần chạy.

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
| --------------------- | ---------------------- |
| Ngẫu nhiên          | 68.17                  |
| Đã xếp             | 16.91                  |
| Xếp ngược          | 33.33                  |
| Đã xếp, đảo 1%   | 26.22                  |

Số đo là trung vị của 5 lần chạy trên cùng máy, mỗi lần lấy trung bình 3 lần `timeit`, thực hiện bởi `nghien_cuu.py`.

Tính ổn định và Timsort:

- **Tính ổn định (stability):** một thuật toán sắp xếp ổn định giữ nguyên thứ tự ban đầu của các phần tử có khóa bằng nhau. Trong `nghien_cuu.py`, danh sách `[["ShadowFox", 2350], ["KiraVN", 2350], ["Tí Nị", 2100]]` sau khi `sorted(..., key=lambda p: -p[1])` vẫn cho `ShadowFox` đứng trước `KiraVN` dù hai người bằng 2350 điểm. Nhờ vậy `top_fast` tự động thực hiện đúng quy tắc “bằng điểm thì người đăng ký trước xếp trước”.
- **Cơ chế Timsort:** Timsort kết hợp Merge Sort và Insertion Sort. Thuật toán quét dữ liệu để nhận diện các đoạn con đã có thứ tự tăng hoặc giảm tự nhiên gọi là **runs**; run giảm được đảo thành tăng, run ngắn được mở rộng bằng Insertion Sort đến kích thước tối thiểu `minrun`, sau đó các run được trộn (merge) với nhau. Nhờ tận dụng các run dài có sẵn, dữ liệu **Đã xếp** hoặc **Xếp ngược** chỉ mất thời gian gần `O(n)`, còn dữ liệu **Đã xếp, đảo 1%** cũng nhanh hơn **Ngẫu nhiên**; trường hợp ngẫu nhiên là `O(n log n)`. Kết quả đo phản ánh đúng: 16.91 ms (đã xếp) và 33.33 ms (xếp ngược) so với 68.17 ms (ngẫu nhiên).

Nguồn đã đọc:

- Python Documentation – *Sorting HOW TO*: https://docs.python.org/3/howto/sorting.html
- Tim Peters – *listsort.txt* (mô tả Timsort trong CPython): https://github.com/python/cpython/blob/main/Objects/listsort.txt
- Wikipedia – *Timsort*: https://en.wikipedia.org/wiki/Timsort
- Ghi chú: có tham khảo AI để kiểm chứng khái niệm tính ổn định và cơ chế Timsort theo quy định Mức AI-1.
