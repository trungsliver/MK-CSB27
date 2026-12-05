# ============ QUEUE - Hàng đợi ============

# Khái niệm: cấu trúc dữ liệu
# Nguyên tắc hoạt động: FIFO (First In First Out) - Vào trước ra trước

# Ví dụ:
    # Xếp hàng đợi thanh toán trong siêu thị
    # Hàng đợi in tài liệu

# Các thao tác cơ bản:
    # Khởi tạo
        # Cách 1
queue1 = []
        # Cách 2
from collections import deque
queue2 = deque()

    # enqueue (thêm phần tử vào cuối hàng đợi)
queue1.append('A')
queue1.append('B')
print('Queue1 sau khi enqueue:', queue1)