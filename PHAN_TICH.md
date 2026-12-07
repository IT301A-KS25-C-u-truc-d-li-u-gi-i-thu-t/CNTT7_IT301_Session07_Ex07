Phân tích lỗi: gộp danh sách phát được chia sẻ
1. Hình vẽ hai danh sách sau lệnh target.tail.next = source.head
mine.head
    ↓
 [ZM001] → [ZM002] → [ZM003] ──┐
                        ↑      ↓
                   mine.tail [ZM003] → [ZM004] → [ZM005] → None
                               ↑                    ↑
                          shared.head          shared.tail
Ba node ZM003 (thứ hai), ZM004, ZM005 vốn thuộc shared, nhưng sau khi nối, cả hai danh sách đều truy cập chung các node này. Không có node mới được tạo. Bài ZM003 bị trùng vì không kiểm tra trước khi nối.
2. Vì sao ZM006 xuất hiện trong danh sách của tôi?
Khi gọi shared.add_last("ZM006"), phương thức cập nhật next của node ZM005 để trỏ tới node ZM006 mới. Vì mine cũng dùng chung node ZM005 nên khi duyệt từ mine.head, chương trình đi tới cả ZM006. Tuy nhiên, mine.size không được cập nhật theo thay đổi này.
3. mine.tail trỏ tới đâu sau lệnh nối? Gọi mine.add_last("ZM007") thì hai danh sách ra sao?
mine.tail vẫn trỏ tới node ZM003 ban đầu của mine, không phải ZM005.

Khi gọi mine.add_last("ZM007"), lệnh self.tail.next = node ghi đè liên kết từ ZM003 ban đầu tới shared.head.
mine:   ZM001 → ZM002 → ZM003 → ZM007 → None
shared: ZM003 → ZM004 → ZM005 → None
Ba node được nối từ nguồn không còn xuất hiện trong mine, nhưng vẫn tồn tại nguyên vẹn trong shared. mine.tail chuyển sang ZM007, còn mine.size tăng từ 6 lên 7 dù thực tế chỉ có 4 node. Ví dụ này xét ngay sau lệnh nối, trước khi thêm ZM006.
4. Cách đưa từng bài của source vào target để hai danh sách độc lập
Dùng current = source.head để duyệt từng node nguồn. Với mỗi bài chưa có trong đích, gọi target.add_last(current.value).

Phương thức add_last() tạo một node mới, tự cập nhật head, tail, size. Hai danh sách chỉ có thể chứa cùng giá trị mã bài, không dùng chung node. Không thay đổi liên kết của nguồn.
5. Cách kiểm tra bài đã có; khi nào tăng biến đếm
Dùng target.find(current.value) is None để kiểm tra bài chưa tồn tại. Không dùng if not target.find(...) vì vị trí 0 cũng được xem là False trong Python.

Khởi tạo added = 0. Chỉ tăng added sau khi gọi target.add_last() thành công. Nếu bài đã có thì bỏ qua. Việc kiểm tra trên danh sách đích hiện tại cũng giúp loại bỏ các bài trùng trong chính nguồn.
6. Vì sao target rỗng báo AttributeError? Cách mới có cần xử lý riêng không?
Khi đích rỗng, target.tail = None. Lệnh target.tail.next = source.head truy cập thuộc tính next của None nên gây AttributeError.

Cách mới không cần xử lý riêng vì add_last() đã kiểm tra self.head is None và gán cả head, tail tới node mới. Nếu nguồn rỗng, vòng lặp không chạy và hàm trả về 0.
7. Chi phí của cách làm đúng theo n và m; phần tốn nhất
- n: số bài ban đầu của target.
- m: số bài của source.
- Duyệt nguồn: O(m).
- Thêm cuối bằng add_last(): O(1) mỗi bài.
- Tìm kiếm bằng find(): O(n + i) trong trường hợp xấu nhất, với i là số bài đã thêm trước đó.
Nếu tất cả m bài đều mới, tổng số lượt kiểm tra là:
n + (n + 1) + ... + (n + m - 1)
= mn + m(m - 1)/2
Tổng thời gian trường hợp xấu nhất: O(m(n + m)) (với m >= 1). Phần tốn nhất là tìm kiếm bài trùng vì phải duyệt lại danh sách đích nhiều lần.

Bộ nhớ phụ trợ: O(1), không dùng list hay set. Bộ nhớ dành cho các node mới: O(k), với k là số bài thực sự được thêm (k <= m).
8. Khi nào nối thẳng hai danh sách là chấp nhận được?
Có thể nối thẳng khi muốn chuyển toàn bộ node của danh sách nguồn sang danh sách đích, không cần giữ nguồn độc lập và không cần loại bỏ bài trùng (hoặc đã bảo đảm không trùng).

Cần bảo đảm hai danh sách không dùng chung node từ trước, không tự nối vào chính mình, xử lý danh sách rỗng, cập nhật đúng head, tail, size của đích và đặt head, tail của nguồn về None, size về 0 sau khi chuyển. Khi các điều kiện được bảo đảm trước, thao tác chuyển có thể thực hiện trong O(1).