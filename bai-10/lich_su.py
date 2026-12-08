"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""

import sys


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None      # bài vừa nghe gần nhất
        self.tail = None      # bài nghe lâu nhất
        self.size = 0         # số bài trong lịch sử
        self.limit = limit    # số bài tối đa được giữ

    def record(self, code, title):
        """Ghi nhận một lượt nghe. Trả về thông báo (xem đề, mục 2.1)."""
        normalized_code = code.strip().upper()
        normalized_title = title.strip()
        value = f"{normalized_code} - {normalized_title}"

        node = self.head
        while node is not None:
            if node.value.split(" - ", 1)[0] == normalized_code:
                if node is self.head:
                    return f"Bài {normalized_code} đang ở đầu lịch sử."

                self._detach(node)
                self._prepend(node)
                return f"Đã đưa lên đầu: {node.value}"
            node = node.next

        self._prepend(Node(value))
        if self.size > self.limit:
            oldest_value = self.tail.value
            self._detach(self.tail)
            return (
                f"Đã ghi: {value} "
                f"(bỏ bài cũ nhất: {oldest_value})"
            )
        return f"Đã ghi: {value}"

    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử. Trả về thông báo (xem đề, mục 2.2)."""
        normalized_code = code.strip().upper()

        node = self.head
        while node is not None:
            if node.value.split(" - ", 1)[0] == normalized_code:
                value = node.value
                self._detach(node)
                return f"Đã xóa khỏi lịch sử: {value}"
            node = node.next

        return f"Không tìm thấy bài {normalized_code} trong lịch sử."

    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước (xem đề, mục 2.3)."""
        if self.head is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        node = self.head
        while node is not None:
            lines.append(f"{len(lines) + 1}. {node.value}")
            node = node.next
        return lines

    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước, đi từ tail theo prev (xem đề, mục 2.4)."""
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        node = self.tail
        while node is not None:
            lines.append(f"{len(lines) + 1}. {node.value}")
            node = node.prev
        return lines

    def _detach(self, node):
        """Gỡ node khỏi danh sách và cập nhật head, tail, size."""
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None
        self.size -= 1

    def _prepend(self, node):
        """Đưa node vào đầu danh sách và cập nhật head, tail, size."""
        node.prev = None
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node
        self.size += 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))
    for line in history.to_lines():
        print(line)
    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)
    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))
    for line in history.to_lines():
        print(line)
    print("Bài cũ nhất:", history.tail.value)
