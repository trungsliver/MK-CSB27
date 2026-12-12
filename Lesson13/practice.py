# Bài 1: Cho mảng số nguyên numbers gồm n phần tử. 
# Yêu cầu: Hãy tìm tất cả các phần tử xuất hiện nhiều hơn 1 lần.
def find_duplicates(arr, frequency=2):
    # Tạo dictionary lưu số lần xuất hiện của từng phần tử
    count_dict = {}
    # Đếm số lần xuất hiện của từng phần tử trong mảng
    for num in arr:
        if num in count_dict:
            count_dict[num] += 1
        else:
            count_dict[num] = 1
    # Lọc danh sách lưu các phần tử xuất hiện nhiều hơn 1 lần
    duplicates = []
    for key, value in count_dict.items():
        if value >= frequency:
            duplicates.append(key)
    return duplicates

num1 = [1, 2, 2, 3, 3]
print(find_duplicates(num1))   # Output: [2, 3]
num2 = [4, 5, 6, 7]
print(find_duplicates(num2))   # Output: []
num3 = [1, 1, 1, 1, 1]
print(find_duplicates(num3))   # Output: [1]

# Bài 2: Cho hai mảng students và sandwiches, với:   
    # sandwiches[i] là loại sandwich tròn (1) hoặc vuông (0) của sandwich thứ i trong stack.   
    # students[j] là loại sandwich mà học sinh thứ j trong queue muốn ăn.  
    # Yêu cầu: Hãy viết chương trình tìm số học sinh đói bụng (số học sinh không thể ăn được sandwich nào do không hợp sở thích).   
def count_students(students:list, sandwiches:list):
    # Đếm tổng số hóc sinh thích ăn sandwich tròn (1) và vuông (0)
    count_0, count_1 = 0, 0
    for student in students:
        if student == 0: count_0 += 1
        if student == 1: count_1 += 1
    # Duyệt qua từng sandwiches
    for sandwich in sandwiches:
        if sandwich == 0 and count_0 > 0:
            count_0 -= 1
        elif sandwich == 1 and count_1 > 0:
            count_1 -= 1
        else:
            break    
    # Trả về số học sinh đói bụng
    return count_0 + count_1

stu1 = [1, 1, 0, 0]
sand1 = [0, 1, 0, 1]
print(count_students(stu1, sand1))   # Output: 0
stu2 = [1, 1, 1, 0, 0, 1]
sand2 = [1, 0, 0, 0, 1, 1]
print(count_students(stu2, sand2))   # Output: 3

# Bài 3: Sử dụng OOP để mô phỏng bộ bài tú lơ khơ (52 lá)
# Yêu cầu:
    # - 2 class: Card (lá bài) và Deck (bộ bài)
    # - Class Card có các thuộc tính: rank (hạng bài), suit (chất bài): 2 of Hearts, Ace of Spades, v.v.
    # - Class Deck có thuộc tính: cards (danh sách các lá bài)
    # - Class Deck có các phương thức: shuffle (xáo bài), deal (chia bài), display (hiển thị)

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def display_info(self):
        return f"{self.rank} {self.suit}"

class Deck:
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
    suits = ['♥️', '♦️', '♣️', '♠️']

    def __init__(self):
        # Tạo danh sách các lá bài trong bộ bài
        self.cards = []
        # Thêm từng lá bài vào bộ bài
        for suit in self.suits:
            for rank in self.ranks:
                self.cards.append(Card(rank, suit))

    def display(self):
        # Hiển thị thông tin của từng lá bài trong bộ bài
        for card in self.cards:
            print(card.display_info())

    def shuffle(self):
        import random
        # Xáo trộn danh sách các lá bài trong bộ bài
        random.shuffle(self.cards)

    def deal(self):
        # Chia bài: trả về lá bài đầu tiên trong bộ bài và loại bỏ nó khỏi bộ bài
        if len(self.cards) > 0:
            return self.cards.pop(0)
        else:
            return None

# =================== TEST ===================
deck = Deck()
deck.display()
deck.shuffle()
print("After shuffling:")
deck.display()
for i in range(53):
    print(f"Dealt card {i+1}:", deck.deal())