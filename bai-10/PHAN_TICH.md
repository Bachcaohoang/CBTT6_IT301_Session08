# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng | Đầu vào | Trường hợp thường | Trường hợp đặc biệt |
|---|---|---|---|
| `record(code, title)` | `code: str`, `title: str` | Chuẩn hóa mã bằng `strip().upper()`, tên bằng `strip()`. Bài mới trả về `str` dạng `Đã ghi: MÃ - TÊN`. | Bẫy 1: đầu vào có khoảng trắng/mã thường vẫn được chuẩn hóa. Bẫy 2: bài đã có nhưng không ở đầu thì chuyển chính node đó lên đầu, trả về `Đã đưa lên đầu: MÃ - TÊN`. Bẫy 3: bài đã ở đầu, giữ nguyên và trả về `Bài MÃ đang ở đầu lịch sử.` Bẫy 4: nếu thêm bài mới vượt `limit`, bỏ `tail` và ghi bài bị bỏ trong thông báo. |
| `remove_song(code)` | `code: str` | Mã được chuẩn hóa bằng `strip().upper()`. Nếu tìm thấy, gỡ node và trả về `Đã xóa khỏi lịch sử: MÃ - TÊN`. | Bẫy 5: không tìm thấy thì giữ nguyên danh sách và trả về `Không tìm thấy bài MÃ trong lịch sử.` Xóa ở đầu, cuối hoặc node duy nhất phải cập nhật đúng `head`, `tail`, `size`. |
| `to_lines()` | Không có | Trả về `list[str]`, đánh số từ 1 theo thứ tự `head` đến `tail`. | Rỗng: `["Chưa có lịch sử nghe."]`. |
| `to_lines_oldest_first()` | Không có | Trả về `list[str]`, đánh số từ 1 theo thứ tự `tail` đến `head`. | Rỗng: `["Chưa có lịch sử nghe."]`. |

## 2. Giải pháp

Tách thao tác sửa liên kết thành hai phương thức phụ dùng chung:

- `_detach(node)` gỡ một node bất kỳ và giảm `size`.
- `_prepend(node)` đưa một node vào đầu và tăng `size`.

`record` dùng `_detach` rồi `_prepend` khi nghe lại bài không ở đầu; `remove_song` dùng `_detach`. Thêm bài mới dùng `_prepend`. Khi vượt giới hạn, gỡ `tail` bằng `_detach`; thao tác này O(1), không cần duyệt tìm node trước `tail`.

### Bốn trường hợp gỡ node

Quy ước `P` là node trước, `X` là node cần gỡ, `N` là node sau.

**Node ở đầu (có node sau):**

```text
Trước: head -> [X] <-> [N]       (X.prev = None)
Sau:   head ------> [N]          (N.prev = None)
```

Cập nhật `head = X.next`, rồi đặt `head.prev = None`. `tail` không đổi.

**Node ở giữa:**

```text
Trước: [P] <-> [X] <-> [N]
Sau:   [P] <----------> [N]
```

Cập nhật `P.next = N` và `N.prev = P`. `head`, `tail` không đổi.

**Node ở cuối (có node trước):**

```text
Trước: [P] <-> [X] <- tail       (X.next = None)
Sau:   [P] <- tail               (P.next = None)
```

Cập nhật `tail = X.prev`, rồi đặt `tail.next = None`. `head` không đổi.

**Node duy nhất:**

```text
Trước: head, tail -> [X]
Sau:   head = None; tail = None
```

Cả hai nhánh `node.prev is None` và `node.next is None` cùng cập nhật `head` và `tail` về `None`. Mọi trường hợp đều đặt `X.prev = X.next = None` và giảm `size` đúng một.

## 3. Mã giả của `record`

```text
chuẩn hóa code và title; tạo chuỗi value
tìm node có mã bằng code trong danh sách

nếu tìm thấy node:
    nếu node là head:
        trả về "Bài MÃ đang ở đầu lịch sử."
    _detach(node)
    _prepend(node)                  # dùng lại chính node cũ; size không đổi
    trả về "Đã đưa lên đầu: value"

_prepend(node mới với value)
nếu size > limit:
    lưu value của tail
    _detach(tail)
    trả về thông báo ghi bài mới kèm bài cũ nhất vừa bỏ
trả về thông báo ghi bài mới
```

## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `record` | O(n) | Tìm mã trong danh sách là O(n); gỡ, thêm đầu và (nếu cần) bỏ `tail` đều O(1). |
| `remove_song` | O(n) | Có thể phải duyệt toàn bộ danh sách để tìm mã; gỡ node sau khi tìm thấy O(1). |
| `to_lines` | O(n) | Đi qua mỗi node một lần từ `head`. |
| `to_lines_oldest_first` | O(n) | Đi qua mỗi node một lần từ `tail`. |

Trong `record`, bước tìm bài đã có là O(n). Chuẩn hóa chuỗi, tạo node, `_detach`, `_prepend` và bỏ `tail` sau khi vượt giới hạn đều O(1) theo số bài trong lịch sử.
