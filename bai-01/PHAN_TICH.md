# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

| Vòng lặp | `current` trước vòng | `total` sau vòng | `current` sau vòng |
|---|---|---:|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp cũ dừng khi `current` ở node ZM004, vì `current.next` là `None`. Node cuối này chưa được đếm, nên kết quả chỉ là 3.

## 2. Điều kiện đúng của vòng while trong count

Điều kiện phải là `while current is not None:`. Như vậy vòng lặp xử lý cả node cuối cùng rồi dừng khi `current` chuyển thành `None`.

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Danh sách rỗng có `self.head` là `None`, nên `current` cũng là `None`. Điều kiện cũ truy cập `current.next`, tương đương gọi `.next` trên `None`, gây `AttributeError`. Với điều kiện `current is not None`, thân vòng lặp không chạy và phương thức trả về `total`, tức 0; lỗi không còn.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Mã cũ dời chính `self.head` qua từng node. Khi `find("ZM003")` trả về vị trí 2, `head` đã bị đổi để trỏ tới node ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Các node này không bị xóa ngay chỉ vì `head` bị dời; tuy nhiên, từ `head` hiện tại không thể đi ngược về ZM001 và ZM002 vì danh sách liên kết đơn chỉ có chiều `next`. Nếu không còn tham chiếu nào khác tới chúng, chúng không còn được truy cập từ danh sách và có thể được bộ thu gom rác thu hồi.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Sau lần tìm ZM003, `head` trỏ tới ZM003. Lần tìm ZM999 kiểm tra ZM003 ở vị trí 0 rồi ZM004 ở vị trí 1; sau đó `head` thành `None` và biến `position` là 2. Mã cũ trả về `position`, nên kết quả là 2. Khi không tìm thấy, phương thức phải trả về `None`.

## 7. Vòng lặp của find viết lại với biến current

```python
position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None
```

## 8. Big-O thời gian của count và find, kèm lý do

Cả `count` và `find` đều có thời gian O(n) trong trường hợp xấu nhất, với n là số node. `count` phải duyệt toàn bộ danh sách; `find` có thể phải kiểm tra toàn bộ danh sách nếu bài ở cuối hoặc không tồn tại. `find` có thể kết thúc sớm nếu gặp bài ở đầu, nhưng độ phức tạp trường hợp xấu nhất vẫn là O(n).
