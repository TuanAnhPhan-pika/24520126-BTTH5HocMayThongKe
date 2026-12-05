# BÀI TẬP THỰC HÀNH 5 MÔN HỌC MÁY THỐNG KÊ

**SINH VIÊN**  PHAN TUẤN ANH

**MSSV**  24520126

## 1. GIỚI THIỆU

Cài đặt **K-means** bằng NumPy để tìm 3 cụm trên dữ liệu Gaussian hai chiều. Chương trình khởi tạo tâm ngẫu nhiên, gán mỗi điểm vào tâm gần nhất ở bước E và tính lại tâm bằng trung bình các điểm trong cụm ở bước M. Hai bước lặp cho đến khi các tâm hội tụ hoặc đạt giới hạn số vòng lặp.

## 2. CHI TIẾT CÁC BÀI TẬP

### CÂU 1 (Assignment 1)

- **File** [assignment1.py](assignment1.py)
- **Nội dung** Sinh 200 điểm cho mỗi nhóm và xem ảnh hưởng của khởi tạo tâm ngẫu nhiên.

### CÂU 2 (Assignment 2)

- **File** [assignment2.py](assignment2.py)
- **Nội dung** Sinh lần lượt 1.200, 200 và 1.000 điểm để xem ảnh hưởng của chênh lệch kích thước nhóm.

### CÂU 3 (Assignment 3)

- **File** [assignment3.py](assignment3.py)
- **Nội dung** Sinh 200 điểm cho mỗi nhóm. Tăng phương sai theo trục `x` của nhóm thứ ba từ 1 lên 10 để xem ảnh hưởng của cụm trải rộng.

Ba câu dùng chung lớp `KMeans` trong [kmeans.py](kmeans.py). [main.py](main.py) gọi lần lượt cả ba câu.

## 3. DỮ LIỆU

NumPy sinh dữ liệu từ ba phân phối Gaussian có tâm lần lượt là `(2, 2)`, `(8, 3)` và `(3, 6)`.

| Câu | Nhóm 1 | Nhóm 2 | Nhóm 3 | Tổng số điểm | Hiệp phương sai |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 200 | 200 | 200 | 600 | Cả ba nhóm dùng `diag(1, 1)` |
| 2 | 1.200 | 200 | 1.000 | 2.400 | Cả ba nhóm dùng `diag(1, 1)` |
| 3 | 200 | 200 | 200 | 600 | Hai nhóm đầu dùng `diag(1, 1)`, nhóm 3 dùng `diag(10, 1)` |

## 4. KẾT QUẢ VÀ NHẬN XÉT

| Câu | Ba tâm cụm trong một lần chạy, làm tròn 2 chữ số |
| --- | --- |
| 1 | `(8.19, 2.98)`, `(1.97, 1.98)`, `(3.05, 5.96)` |
| 2 | `(7.93, 2.97)`, `(1.99, 2.06)`, `(3.02, 6.02)` |
| 3 | `(7.79, 3.53)`, `(2.04, 2.01)`, `(1.90, 6.13)` |

- **Câu 1.** Khi giữ nguyên 600 điểm và thử 20 cách khởi tạo, inertia dao động từ `1119.99` đến `2702.93`. Khởi tạo tâm có thể làm K-means hội tụ đến các cách chia cụm khác nhau.
- **Câu 2.** Cụm nhỏ vẫn được tìm thấy trong lần chạy ở bảng. Mỗi điểm góp một hạng vào tổng bình phương khoảng cách, nên các cụm đông điểm có thể ảnh hưởng nhiều hơn đến cách chia cụm.
- **Câu 3.** Nhóm thứ ba trải rộng theo trục x. Một số điểm ở rìa có thể gần tâm cụm khác hơn, làm lệch các tâm ước lượng.

Tọa độ và thứ tự tâm cụm có thể thay đổi giữa các lần chạy do dữ liệu và tâm ban đầu được chọn ngẫu nhiên.

## 5. HƯỚNG DẪN CÀI ĐẶT

Dùng Python 3.10 trở lên. Mở PowerShell tại thư mục BTTH5 và cài NumPy.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy
```

## 6. HƯỚNG DẪN CHẠY CHƯƠNG TRÌNH

Chạy cả ba câu. Chương trình in nhãn `Cau1`, `Cau2`, `Cau3` và ma trận tâm cụm của từng câu.

```powershell
.\.venv\Scripts\python.exe main.py
```

Chạy từng câu riêng.

```powershell
.\.venv\Scripts\python.exe assignment1.py
.\.venv\Scripts\python.exe assignment2.py
.\.venv\Scripts\python.exe assignment3.py
```
