# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng lệnh nào?

Khi tìm thấy `ZM003`, mã cũ nối node trước nó (`ZM002`) với node sau nó (`ZM004`), nhưng không giảm `playlist.size`. Sau đó `playlist.add_first(code)` tạo node đầu mới và tăng `size` thêm 1. Vì vậy thứ tự node đúng nhưng `size` từ 4 thành 5. Cần giảm `playlist.size` đi 1 ngay sau khi gỡ node và trước khi gọi `add_first`.

## 2. Lần gọi thứ hai: tail trỏ tới node nào sau khi gỡ? Lệnh cần thêm

`ZM004` đang là node cuối. Sau lệnh `prev.next = prev.next.next`, `prev.next` thành `None`, nhưng `playlist.tail` vẫn trỏ tới node `ZM004` vừa bị tách khỏi danh sách. Khi phát hiện node cần gỡ là tail, cần cập nhật `playlist.tail = prev` ngay sau khi nối lại liên kết và trước khi thêm node lên đầu.

## 3. Lần gọi thứ ba: vì sao có hai bài ZM004?

Vòng lặp cũ chỉ so sánh `prev.next.value`, nên không xét node `head` (node mà `prev` đang trỏ tới). Ở lần gọi thứ ba, `ZM004` đã ở đầu; vòng lặp đi qua các node phía sau mà không tìm thấy mã này, rồi vẫn gọi `add_first("ZM004")`. Node cũ vẫn ở đầu và một node mới cùng mã được thêm vào, thành hai bài `ZM004`.

## 4. Lần gọi với ZM999: vì sao bài vẫn được thêm và hàm trả True?

Khi không tìm thấy mã, vòng `while` kết thúc vì `prev.next is None`. Mã cũ không phân biệt trường hợp này với tìm thấy bài: nó vẫn gọi `add_first(code)` vô điều kiện rồi trả về `True`. Do đó `ZM999` bị thêm dù không có trong danh sách.

## 5. Vì sao ZM005 không xuất hiện?

Sau khi gỡ node cuối `ZM004`, `tail` cũ vẫn trỏ tới node đã tách khỏi chuỗi bắt đầu từ `head`. `add_last("ZM005")` nối bài mới vào node tail cũ ấy và cập nhật `tail`, nhưng nhánh này không còn nối với `head`. Vì `to_text` duyệt từ `head`, `ZM005` không xuất hiện.

## 6. Vì sao danh sách rỗng báo AttributeError?

Với danh sách rỗng, `playlist.head` là `None`, nên `prev = playlist.head` cũng là `None`. Điều kiện `while prev.next is not None` cố truy cập thuộc tính `next` của `None`, gây `AttributeError`. Hàm phải kiểm tra `head is None` và trả về `False` trước khi truy cập node.

## 7. Các trường hợp play_now phải kiểm tra và giá trị trả về

Trước tiên kiểm tra danh sách rỗng, sau đó kiểm tra node đầu. Nếu bài không ở đầu, duyệt để tìm node cần chuyển; nếu không tìm thấy thì trả về mà không sửa danh sách. Khi tìm thấy ở giữa hoặc cuối, gỡ node, cập nhật `tail` nếu cần, giảm `size`, rồi thêm bài lên đầu.

| Trường hợp | Việc cần làm | Trả về |
|---|---|---|
| Danh sách rỗng | Không sửa danh sách | `False` |
| Bài đã ở đầu | Không thay đổi danh sách | `True` |
| Không có bài | Kết thúc tìm kiếm, không sửa danh sách | `False` |
| Bài ở giữa | Gỡ node, giảm `size`, thêm lên đầu | `True` |
| Bài ở cuối | Gỡ node, đặt `tail` thành node trước, giảm `size`, thêm lên đầu | `True` |

## 8. Big-O thời gian của play_now và lý do

Độ phức tạp thời gian là **O(n)** với `n` là số bài. Trường hợp xấu nhất phải duyệt gần như toàn bộ danh sách để tìm mã bài hoặc xác định bài không có. Các thao tác cập nhật liên kết, `head`, `tail` và `size` sau khi tìm thấy đều là **O(1)**.
