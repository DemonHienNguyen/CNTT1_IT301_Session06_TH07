# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)    | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------------------------- | -------------------------- | ---------------------------- | --------------------------- |
| `add_turn`                  | list[int], str             | int                          | ValueError                  |
| `unique_v1`, `unique_v2` | list[int]                  | list đẫ được thu gọn   | []                          |
| `count_turns`               | list[int], str             | int                          | ValueError                  |
| `benchmark`                 | list[int], int(Nếu  có) | str                          | không có                  |

## 2. Luồng chương trình

Tạo `turns` từ dữ liệu mẫu.
In menu chính và đọc lựa chọn:

- **1 Ghi lượt:** đọc chuỗi mã, kiểm tra và thêm bằng `add_turn`; in mã đủ 6 chữ số và tổng số lượt. Nếu sai, báo lỗi và quay lại menu.
- **2 Danh sách người chơi:** hiện menu phụ; chọn `unique_v1` hoặc `unique_v2`; in tổng số mã duy nhất và tối đa 10 mã đầu theo thứ tự tham gia.
- **3 Đếm lượt:** đọc mã, kiểm tra và gọi `count_turns`; in số lượt tương ứng.
- **4 Đo:** gọi `benchmark` với `2000`, `4000`, `8000`; in thời gian của hai giải pháp.
- **5  Thoát:** in thông báo kết thúc và dừng vòng lặp.

3. Nếu lựa chọn menu hoặc dữ liệu không hợp lệ, in thông báo lỗi và tiếp tục; chương trình không kết thúc do lỗi nhập liệu.

## 3. Hai giải pháp

### Giải pháp 1:

Khởi tạo danh sách kết quả rỗng. Với mỗi lượt, dò danh sách kết quả; nếu mã chưa có thì thêm vào. Cách này tự nhiên giữ thứ tự xuất hiện đầu tiên.

### Giải pháp 2:

Mã người dùng luôn nằm trong đoạn `0..999999`. Tạo danh sách Boolean `seen` có `1.000.000` phần tử. Mỗi mã dùng trực tiếp làm chỉ số: nếu `seen[mã]` là `False`, đánh dấu và thêm mã vào kết quả. Duyệt lượt theo thứ tự ban đầu nên thứ tự người chơi được giữ nguyên.

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                                 | Giải pháp 2                                                                    |
| -------------------------- | --------------------------------------------- | -------------------------------------------------------------------------------- |
| Tốc độ (Big-O, số đo) | O(n^2)                                        | O(n + u) với u là miền mã                                                    |
| Bộ nhớ phụ (getsizeof)  | O(n)                                          | O(u)                                                                             |
| Độ dễ đọc             | Dễ hình dung và dễ đọc hơn             | Khó để hình dung với mảng đôi cũng như cách để mảng ánh xạ đến |
| Dễ bảo trì              | Dễ bảo trì hơn                            | Khó để mà bảo trì                                                          |
| Phù hợp đợt 12.12      | không phù hợp với nhiều số lượng lớn | phù hợp với cả số lượng nhỏ và số lượng lớn                         |

Phiên bản Python, máy đo: 3.12, máy window 11

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 2.000 | 8.119800011627376  | 3.437500010477379  |
| 4.000 | 41.12969999550842  | 3.8898999919183552 |
| 8.000 | 150.2782000170555  | 7.590599998366088  |

Lựa chọn và lý do: Nên chọn giải pháp 2 vì đối với giải pháp 2 đanng đáp ứng được giới hạn 300.000 lượt, với giải pháp 1 vẫn có hữu ích làm cách đối chiếu đơn giản, cả hai cách đều được kiểm tra và cho cùng kết quả trên dữ liệu mẫu và 200 bộ dữ liệu ngẫu nhiên

Chọn giải pháp 2 cho dữ liệu lớn vì thời gian gần tuyến tính theo số lượt và đáp ứng giới hạn 300.000 lượt. Giải pháp 1 vẫn hữu ích làm cách đối chiếu đơn giản; hai cách đã được kiểm tra cho cùng kết quả trên dữ liệu mẫu và 200 bộ dữ liệu ngẫu nhiên.
