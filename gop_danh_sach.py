"""Tính năng gộp danh sách phát Zing MP3."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Thêm bài vào đầu danh sách
    def add_first(self, value):
        node = Node(value, self.head)
        self.head = node

        if self.tail is None:
            self.tail = node

        self.size += 1

    # Thêm bài vào cuối danh sách
    def add_last(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    # Tìm kiếm bài hát
    def find(self, value):
        position = 0
        current = self.head

        while current is not None:
            if current.value == value:
                return position

            current = current.next
            position += 1

        return None

    # Hiển thị danh sách
    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])


# Gộp danh sách và bỏ qua bài trùng
def append_all(target, source):
    added = 0
    current = source.head

    while current is not None:

        # Kiểm tra bài hát chưa tồn tại
        if target.find(current.value) is None:

            # Tạo node mới và thêm vào cuối target
            target.add_last(current.value)

            # Tăng số bài đã thêm
            added += 1

        # Chuyển sang bài tiếp theo
        current = current.next

    return added


if __name__ == "__main__":

    # Tạo danh sách của tôi
    mine = Playlist()

    for code in ["ZM001", "ZM002", "ZM003"]:
        mine.add_last(code)

    # Tạo danh sách của bạn
    shared = Playlist()

    for code in ["ZM003", "ZM004", "ZM005"]:
        shared.add_last(code)

    # Gộp hai danh sách
    print("Số bài đã thêm:", append_all(mine, shared))
    print("Danh sách của tôi:", mine.to_text())
    print("Số bài:", mine.size, "| bài cuối:", mine.tail.value)

    # Bạn bè thêm bài mới
    shared.add_last("ZM006")

    print("Danh sách của bạn:", shared.to_text())
    print("Danh sách của tôi:", mine.to_text())

    # Gộp vào danh sách rỗng
    new_list = Playlist()

    print("Số bài đã thêm vào danh sách mới:",
        append_all(new_list, shared))

    print("Danh sách mới:", new_list.to_text())