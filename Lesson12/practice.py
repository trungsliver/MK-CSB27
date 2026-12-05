# Bài 1: Tạo Queue đơn giản
# Yêu cầu:
#   - Tạo Queue ban đầu rỗng
from collections import deque
queue = deque()
#   - Viết hàm is_empty() kiểm tra Queue rỗng
def is_empty(queue):
    return len(queue) == 0
#   - Viết hàm enqueue(item) thêm phần tử vào Queue
def enqueue(queue, item):
    queue.append(item)
#   - Viết hàm dequeue() lấy phần tử đầu tiên ra khỏi Queue
def dequeue(queue):
    if not is_empty(queue):
        return queue.popleft()
    else:
        return None
#   - Viết hàm peek() xem phần tử đầu tiên mà không xóa
def peek(queue):
    if not is_empty(queue):
        return queue[0]
    else:
        return None
#   - Viết hàm size() đếm số lượng phần tử trong Queue
def size(queue):
    return len(queue)
#   - Viết hàm display() hiển thị Queue
def display(queue):
    print('Queue:', list(queue))
#   - Thêm các số: 10, 20, 30, 40, 50
enqueue(queue, 10)
enqueue(queue, 20)
enqueue(queue, 30)
enqueue(queue, 40)
enqueue(queue, 50)
display(queue)
#   - Thêm tiếp các số: 60, 70
enqueue(queue, 60)
enqueue(queue, 70)
display(queue)
#   - Lấy ra 2 phần tử đầu tiên
dequeue(queue)
dequeue(queue)
#   - In Queue và số lượng phần tử còn lại
display(queue)
print('Số lượng phần tử còn lại:', size(queue))
#   - Đảo ngược Queue bằng cách sử dụng Stack, không dùng reverse()
stack = []
while not is_empty(queue):
    stack.append(dequeue(queue))
while stack:
    enqueue(queue, stack.pop())
display(queue)
#   - Lấy hết các phần tử ra khỏi Queue
while not is_empty(queue):
    print('Dequeue:', dequeue(queue))
#   - Kiểm tra và xử lý trường hợp Queue rỗng khi sử dụng dequeue() và peek()

# Bài 2: Mô phỏng hàng đợi học sinh xếp hàng ở canteen
# Yêu cầu:
# 	- Danh sách học sinh: ["Nam", "Lan", "Minh"]
# 	- Phục vụ từng học sinh theo thứ tự
students = deque(["Đức Minh", 'Tiến Dũng', 'Ngọc Huy', 'Minh Ngọc', 'Hải Đăng', 'Minh Quân'])
while len(students) > 0:
    student = students.popleft()
    print(f'Phục vụ học sinh: {student}')
    print(f'Học sinh còn lại trong hàng đợi: {list(students)}')
print('Hàng đợi học sinh đã hết.')

# Bài 3: Mô phỏng máy in (Printer Queue)
# Yêu cầu:
# 	- Có danh sách tài liệu cần in
# 	- In lần lượt từng tài liệu
# 	- Khi in xong thì xóa khỏi Queue
documents = deque(['Document1.pdf', 'report.docx', 'slides.pptx', 'image.png'])
while len(documents) > 0:
    document = documents.popleft()
    print(f'In tài liệu: {document}')
    print(f'Tài liệu còn lại trong hàng đợi: {list(documents)}')
print('Tất cả tài liệu đã được in xong.')

# Bài 4: Mô phỏng hệ thống hàng đợi khách hàng (OOP)
# Giả sử bạn đang mô phỏng một hàng đợi khách hàng tại một siêu thị. 
# Mỗi khách hàng có một số nhận dạng duy nhất. 
# Viết chương trình sử dụng queue để quản lý khách hàng vào hàng đợi và phục vụ khách hàng.
# Gợi ý: cần 3 phương thức
#     1. arrive: thêm khách hàng vào hàng đợi
#     2. serve: phục vụ khách hàng đầu tiên trong hàng đợi
#     3. waiting: số lượng khách hàng đang chờ
class SupermarketQueue:
    def __init__(self):
            # Danh sách khách hàng đợi thanh toán
        self.customers = deque()

    # Phương thức arrive: Thêm khách hàng vào hàng đợi
    def arrive(self, customer_name):
        self.customers.append(customer_name)
        print(f'Khách hàng {customer_name} đã đến và xếp hàng đợi.')

    # Phương thức serve: Phục vụ khách hàng đầu tiên trong hàng đợi
    def serve(self):
        if len(self.customers) > 0:
            served_customer = self.customers.popleft()
            print(f'Phục vụ khách hàng: {served_customer}')
        else:
            print('Không có khách hàng nào trong hàng đợi để phục vụ.')

    # Phương thức waiting: Số lượng khách hàng đang chờ
    def waiting(self):
        return len(self.customers)

# ----- Test ------
supermarket_queue = SupermarketQueue()
# Thêm khách hàng vào hàng đợi
supermarket_queue.arrive('Đức Minh')
supermarket_queue.arrive('Tiến Dũng')
supermarket_queue.arrive('Ngọc Huy')
# Phục vụ khách hàng
supermarket_queue.serve()
print(f'Số lượng khách hàng đang chờ: {supermarket_queue.waiting()}')
supermarket_queue.serve()
print(f'Số lượng khách hàng đang chờ: {supermarket_queue.waiting()}')

# Bài 5: Mô phỏng hệ thống nghe nhạc MP3 (OOP)
# Yêu cầu chức năng: 
# 	- Thêm bài hát vào playlist (next up - bài hát phát kế tiếp)
# 	- Xóa bài hát khỏi playlist
# 	- Kiểm tra playlist (hiển thị các bài trong playlist)
# 	- Nghe bài kế tiếp
# 	- Bỏ qua bài hát (skip)

class MP3Player:
    def __init__(self):
        # Danh sách bài hát trong playlist
        self.playlist = deque()
        # Bài hát hiện tại đang phát
        self.current_song = None

    # Thêm bài hát vào playlist
    def add_song(self, song_name):
        if song_name.strip() == "":
            print("Tên bài hát không được để trống.")
            return
        elif song_name in self.playlist:
            print(f"Bài hát '{song_name}' đã có trong playlist.")
            return
        else:
            self.playlist.append(song_name)
            print(f"Đã thêm bài hát '{song_name}' vào playlist.")

    # Hiển thị các bài hát trong playlist
    def show_playlist(self):
        if len(self.playlist) == 0:
            print("Playlist hiện đang trống.")
        else:
            print("Các bài hát trong playlist:")
            for idx, song in enumerate(self.playlist, start=1):
                print(f"{idx}. {song}")

    # Nghe bài hát kế tiếp
    def play_next(self):
        if len(self.playlist) == 0:
            print("Không có bài hát nào trong playlist để phát.")
            self.current_song = None
        else:
            self.current_song = self.playlist.popleft()
            print(f"Đang phát bài hát: '{self.current_song}'")

    # Bỏ qua bài hát hiện tại
    def skip_song(self):
        if self.current_song is None:
            print("Không có bài hát nào đang phát để bỏ qua.")
        else:
            print(f"Đã bỏ qua bài hát: '{self.current_song}'")
            self.play_next()  # Phát bài hát kế tiếp

    # Xóa bài hát khỏi playlist
    def remove_song(self, song_name):
        if song_name in self.playlist:
            self.playlist.remove(song_name)
            print(f"Đã xóa bài hát '{song_name}' khỏi playlist.")
        else:
            print(f"Bài hát '{song_name}' không có trong playlist.")

# ----- Test ------
mp3_player = MP3Player()
    # Tạo menu cho người dùng
while True:
    print("\n--- Menu MP3 Player ---")
    print("1. Thêm bài hát vào playlist")
    print("2. Hiển thị playlist")
    print("3. Nghe bài hát kế tiếp")
    print("4. Bỏ qua bài hát hiện tại")
    print("5. Xóa bài hát khỏi playlist")
    print("6. Thoát")

    choice = input("Chọn một tùy chọn (1-6): ")

    if choice == '1':
        song_name = input("Nhập tên bài hát: ")
        mp3_player.add_song(song_name)
    elif choice == '2':
        mp3_player.show_playlist()
    elif choice == '3':
        mp3_player.play_next()
    elif choice == '4':
        mp3_player.skip_song()
    elif choice == '5':
        song_name = input("Nhập tên bài hát cần xóa: ")
        mp3_player.remove_song(song_name)
    elif choice == '6':
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
    