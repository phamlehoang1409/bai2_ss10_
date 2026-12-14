Phân tích và thiết kế: tổng đài Mobifone

1. Input và Output của từng chức năng
Chức năng 1: Xem hàng chờ
Đầu vào là hàng đợi queue.
Hợp lệ: in từng cuộc gọi kèm số thứ tự và dòng Đang chờ n cuộc gọi.
Bẫy khi hàng trống: in Không có cuộc gọi đang chờ.

Chức năng 2: Có cuộc gọi đến
Đầu vào là chuỗi số điện thoại gồm 10 chữ số bắt đầu bằng 0.
Hợp lệ: sinh mã CG mới theo tổng số lượt đã cấp, thêm vào cuối hàng và in Đã xếp mã và số, vị trí cuối.
Bẫy: số sai định dạng báo Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; số đang có trong hàng chờ báo Lỗi: Số đó đang trong hàng chờ; số đã nghe xong thì gọi lại được bình thường với mã mới.

Chức năng 3: Nhận cuộc gọi
Lấy cuộc gọi ở đầu hàng và in Đang nghe mã và số.
Bẫy khi hàng rỗng: báo ValueError và in Lỗi: Không có cuộc gọi đang chờ.

Chức năng 4: Xem cuộc gọi tiếp theo
Xem phần tử ở head mà không xóa khỏi hàng, in Tiếp theo: mã và số; xem nhiều lần vẫn giữ nguyên số đang chờ.
Bẫy khi hàng rỗng: peek báo IndexError và chương trình in Không có cuộc gọi đang chờ.

Menu chính: Chọn chức năng từ 1 đến 5
Hợp lệ: từ 1 đến 4 thực hiện chức năng tương ứng, 5 in Tổng đài kết thúc ca trực. Tạm biệt! rồi thoát.
Bẫy: lựa chọn sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại.

2. Luồng chương trình
Bước 1: Tạo hàng chờ mẫu gồm 3 cuộc gọi bằng make_queue.
Bước 2: Lặp vô hạn, gọi show_menu và đọc lựa chọn từ bàn phím.
Bước 3: Rẽ nhánh theo lựa chọn 1 đến 4 hoặc thoát ở 5; lỗi dữ liệu được bắt lại để in thông báo và tiếp tục lặp.

3. Sơ đồ head và tail khi nhận đến hết rồi có cuộc gọi mới
Ban đầu 3 cuộc gọi CG001, CG002, CG003: head trỏ CG001, nối CG002, tail trỏ CG003 nối None, size là 3.
Sau khi nhận CG001 và CG002: head dời qua CG002 rồi tới CG003, tail vẫn trỏ CG003, size còn 1.
Sau khi nhận cuộc gọi cuối CG003: head thành None, vì hàng đã rỗng nên tail cũng phải đưa về None, size là 0.
Khi có cuộc gọi mới CG004 đến lúc hàng đang rỗng: tạo node mới CG004, cả head và tail cùng trỏ tới node CG004, size thành 1.

4. Vì sao cần cả head và tail, Big-O và so với list.pop ở đầu
Hàng đợi cần head để lấy hoặc xem phần tử đầu hàng trong O 1, và cần tail để thêm cuộc gọi mới vào cuối hàng trong O 1 mà không phải duyệt từ đầu.
Big-O của enqueue, dequeue, peek, is_empty, size đều là O 1 vì chỉ thao tác trực tiếp qua các con trỏ và biến _size; riêng incoming kiểm tra trùng số và waiting duyệt in toàn bộ hàng tốn O n.
Thao tác list.pop ở đầu không phù hợp khi hàng chờ dài vì mỗi lần lấy ra phải dời toàn bộ n trừ 1 phần tử còn lại sang trái tốn O n, khiến tổng thời gian phục vụ n cuộc gọi tăng lên O n bình phương.
