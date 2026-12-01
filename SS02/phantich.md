# PHÂN TÍCH GIẢI PHÁP KIỂM TRA MÃ VẬN ĐƠN

## 1. Phân tích Input/Output

### Input
- `codes`: List chứa các chuỗi mã vận đơn.
- Mỗi mã có thể viết thường hoặc thừa khoảng trắng.
- Sử dụng hàm `normalize_code()` để chuẩn hóa mã trước khi so sánh.

### Output
- `has_duplicate_v1(codes)`: Trả về `True` nếu có mã trùng, ngược lại `False`.
- `has_duplicate_v2(codes)`: Trả về kết quả tương tự nhưng sử dụng cách làm khác.
- `print_check_message(codes)`: Trả về thông báo phù hợp.

### Xử lý các trường hợp đặc biệt

| Trường hợp | Kết quả |
|---|---|
| Có mã trùng sau chuẩn hóa | True |
| Không có mã trùng | False |
| Mã trùng ở đầu và cuối list | True |
| List rỗng | Chưa có vận đơn để in |
| List có 1 phần tử | Không có mã trùng |
| List 100.000 phần tử | Phải xử lý nhanh, không sửa list gốc |

## 2. Đề xuất giải pháp

### Giải pháp 1: So sánh từng cặp

**Ý tưởng:**

Sử dụng hai vòng lặp để lần lượt so sánh từng cặp mã vận đơn. Trước khi so sánh, hai mã được chuẩn hóa bằng `normalize_code()`. Nếu tìm thấy hai mã giống nhau thì trả về `True`.

**Ví dụ:**

Với list:

`["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`

- So sánh SPX0001 với SPX0002.
- So sánh SPX0001 với SPX0003.
- So sánh SPX0001 với SPX0002.
- Tiếp tục so sánh cho đến khi phát hiện hai mã SPX0002 giống nhau.

Kết quả: `True`.

**Mã giả:**

```text
Hàm has_duplicate_v1(codes):
    Với mỗi vị trí i:
        Với mỗi vị trí j đứng sau i:
            Chuẩn hóa mã thứ i và mã thứ j
            Nếu hai mã giống nhau:
                Trả về True
    Trả về False
```

**Độ phức tạp:**
- Thời gian: O(n²).
- Bộ nhớ phụ: O(1).

### Giải pháp 2: Sắp xếp rồi so sánh liền kề

**Ý tưởng:**

Tạo một list mới chứa các mã đã chuẩn hóa, sau đó sắp xếp list này. Khi đã sắp xếp, các mã giống nhau sẽ nằm cạnh nhau nên chỉ cần duyệt và so sánh hai phần tử liền kề.

**Ví dụ:**

List ban đầu:

`["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`

Sau khi chuẩn hóa và sắp xếp:

`["SPX0001", "SPX0002", "SPX0002", "SPX0003"]`

Hai mã SPX0002 nằm cạnh nhau nên phát hiện được mã trùng.

**Mã giả:**

```text
Hàm has_duplicate_v2(codes):
    Tạo list mới
    Chuẩn hóa từng mã và thêm vào list mới
    Sắp xếp list mới

    Duyệt từ phần tử đầu đến phần tử kế cuối:
        Nếu phần tử hiện tại bằng phần tử tiếp theo:
            Trả về True

    Trả về False
```

**Độ phức tạp:**
- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n).

## 3. Đo thời gian bằng timeit

Sử dụng thư viện `timeit` để đo thời gian thực hiện của hai giải pháp với dữ liệu không có mã trùng.

Dữ liệu thử nghiệm gồm 1.000, 2.000 và 4.000 mã vận đơn. Đây là trường hợp xấu nhất của giải pháp 1 vì phải kiểm tra toàn bộ các cặp mã.

Đoạn mã đo thời gian:

```python
import timeit

from van_don import has_duplicate_v1, has_duplicate_v2

for n in [1000, 2000, 4000]:
    codes = [f"SPX{i:06d}" for i in range(n)]

    time_v1 = timeit.timeit(
        lambda: has_duplicate_v1(codes),
        number=1
    )

    time_v2 = timeit.timeit(
        lambda: has_duplicate_v2(codes),
        number=1
    )

    print(f"n = {n}")
    print(f"V1: {time_v1:.6f} giây")
    print(f"V2: {time_v2:.6f} giây")
```

### Bảng kết quả đo

Điền số liệu thực tế sau khi chạy chương trình trên máy tính của mình.

| Số lượng mã | V1 (giây) | V2 (giây) |
|---:|---:|---:|
| 1.000 | ... | ... |
| 2.000 | ... | ... |
| 4.000 | ... | ... |

**Môi trường đo:**
- Phiên bản Python: Điền kết quả `python --version`.
- Máy đo: Điền tên CPU và RAM của máy tính.
- Thư viện: `timeit` có sẵn trong Python.

## 4. So sánh hai giải pháp

| Tiêu chí | V1: So sánh từng cặp | V2: Sắp xếp |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(1) | O(n) |
| Kết quả đo | Điền số liệu thực tế | Điền số liệu thực tế |
| Dễ đọc, bảo trì | Dễ hiểu nhưng nhiều vòng lặp | Dễ hiểu, dễ bảo trì |
| Phù hợp bài toán | Không phù hợp dữ liệu lớn | Phù hợp dữ liệu lớn |

## 5. Chạy tay trên bẫy 2

Dữ liệu:

`["SPX0009", "SPX0001", "SPX0002", "SPX0009"]`

### Giải pháp 1: So sánh từng cặp

- Lần 1: SPX0009 so với SPX0001 → Khác nhau.
- Lần 2: SPX0009 so với SPX0002 → Khác nhau.
- Lần 3: SPX0009 so với SPX0009 → Giống nhau.

Kết quả: `True`.

Số lần so sánh: 3.

### Giải pháp 2: Sắp xếp rồi so sánh

Sau khi chuẩn hóa và sắp xếp:

`["SPX0001", "SPX0002", "SPX0009", "SPX0009"]`

- Lần 1: SPX0001 so với SPX0002 → Khác nhau.
- Lần 2: SPX0002 so với SPX0009 → Khác nhau.
- Lần 3: SPX0009 so với SPX0009 → Giống nhau.

Kết quả: `True`.

Số lần so sánh trong bước kiểm tra liền kề: 3. Chưa tính các phép so sánh nội bộ khi sắp xếp.

## 6. Lựa chọn giải pháp

Em chọn giải pháp 2 để sử dụng trong hàm `print_check_message()`.

**Lý do:**

- Có độ phức tạp thời gian O(n log n), tốt hơn O(n²) của giải pháp 1.
- Phù hợp với lô hàng lớn có thể lên tới 100.000 vận đơn.
- Tạo list mới nên không làm thay đổi list mã vận đơn ban đầu.
- Không cần sử dụng `set` hoặc `dict`.
- Code dễ đọc và dễ bảo trì.

Vì vậy, giải pháp 2 đáp ứng tốt hơn yêu cầu kiểm tra mã trùng trong vòng 3 giây trước khi in nhãn vận đơn.