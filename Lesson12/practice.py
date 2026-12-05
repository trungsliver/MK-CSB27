# Bài 1: Tạo Queue đơn giản
# Yêu cầu:
#   - Tạo Queue ban đầu rỗng
#   - Viết hàm is_empty() kiểm tra Queue rỗng
#   - Viết hàm enqueue(item) thêm phần tử vào Queue
#   - Viết hàm dequeue() lấy phần tử đầu tiên ra khỏi Queue
#   - Viết hàm peek() xem phần tử đầu tiên mà không xóa
#   - Viết hàm size() đếm số lượng phần tử trong Queue
#   - Viết hàm display() hiển thị Queue
#   - Thêm các số: 10, 20, 30, 40, 50
#   - Thêm tiếp các số: 60, 70
#   - Lấy ra 2 phần tử đầu tiên
#   - In Queue và số lượng phần tử còn lại
#   - Đảo ngược Queue bằng cách sử dụng Stack, không dùng reverse()
#   - Lấy hết các phần tử ra khỏi Queue
#   - Kiểm tra và xử lý trường hợp Queue rỗng khi sử dụng dequeue() và peek()

# Bài 2: Mô phỏng hàng đợi học sinh xếp hàng ở canteen
# Yêu cầu:
# 	- Danh sách học sinh: ["Nam", "Lan", "Minh"]
# 	- Phục vụ từng học sinh theo thứ tự

# Bài 3: Mô phỏng máy in (Printer Queue)
# Yêu cầu:
# 	- Có danh sách tài liệu cần in
# 	- In lần lượt từng tài liệu
# 	- Khi in xong thì xóa khỏi Queue

# Bài 4: Mô phỏng hệ thống hàng đợi khách hàng (OOP)
# Giả sử bạn đang mô phỏng một hàng đợi khách hàng tại một siêu thị. 
# Mỗi khách hàng có một số nhận dạng duy nhất. 
# Viết chương trình sử dụng queue để quản lý khách hàng vào hàng đợi và phục vụ khách hàng.
# Gợi ý: cần 3 phương thức
#     1. arrive: thêm khách hàng vào hàng đợi
#     2. serve: phục vụ khách hàng đầu tiên trong hàng đợi
#     3. waiting: số lượng khách hàng đang chờ

# Bài 5: Mô phỏng hệ thống nghe nhạc MP3 (OOP)
# Yêu cầu chức năng: 
# 	- Thêm bài hát vào playlist (next up - bài hát phát kế tiếp)
# 	- Kiểm tra playlist (hiển thị các bài trong playlist)
# 	- Nghe bài kế tiếp
# 	- Bỏ qua bài hát (skip)