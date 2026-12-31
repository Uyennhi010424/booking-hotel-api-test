# Đọc lại booking và quyền truy cập

Kiểm tra ai được xem thông tin booking: admin xem được, người lạ thì không.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.
- Booking B là booking thứ hai ở phòng tạm, chỉ có ở scenario 57.

Tags: api, booking

* đăng nhập admin
* tạo phòng tạm
* tạo booking A ở phòng "tạm"

## 54. Khi đọc booking theo id bằng token hợp lệ

Admin đọc lại được đúng thông tin đã gửi. Hệ thống không trả email và điện thoại.

Tags: STT-54, S2, A3, P3, success

* đọc booking "A"
* kiểm tra đọc đúng booking "A" của phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra không có email và phone

## 55. Khi đọc booking không có token hoặc token sai

Người chưa đăng nhập hoặc dùng token giả không xem được booking của khách.

Tags: STT-55, S1, A1, P0, fail

   |trường hợp    |cookie   |
   |--------------|---------|
   |không có token|không gửi|
   |token sai     |token=abc|

* đọc booking "A" với cookie <cookie>
* kiểm tra bị từ chối 401 hoặc 403 và không có dữ liệu khách

## 56. Khi id booking không tồn tại hoặc là chữ

Mã booking không có thật thì báo không tìm thấy.

Tags: STT-56, S3, A3, P4, fail

   |trường hợp      |mã booking|
   |----------------|----------|
   |mã không có thật|999999    |
   |là chữ          |abc       |

* đọc booking <mã booking>
* kiểm tra status bằng "404"

## 57. Khi lấy danh sách theo phòng bằng token hợp lệ

Phòng có 2 booking. Admin thấy đủ cả hai, đều của đúng phòng đã chọn và khớp với lịch phòng.

Tags: STT-57, S2, A3, P3, success

Thêm booking thứ hai rồi lấy danh sách:

* tạo booking B ở phòng "tạm" từ "ngày 18" đến "ngày 20"
* lấy danh sách booking của phòng "tạm"

Danh sách có đủ hai booking:

* kiểm tra danh sách có đúng "2" booking và đều của phòng "tạm"
* kiểm tra danh sách có booking "A" của phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra danh sách có booking "B" của phòng "tạm" từ "ngày 18" đến "ngày 20" cho khách chuẩn

Lịch phòng cũng có đủ hai khoảng ngày:

* kiểm tra phòng "tạm" có đúng "2" booking
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 10" đến "ngày 15"
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 18" đến "ngày 20"

## 58. Khi lấy danh sách không có token hoặc token sai

Người chưa đăng nhập hoặc dùng token giả không lấy được danh sách booking.

Tags: STT-58, S1, A1, P0, fail

   |trường hợp    |cookie   |
   |--------------|---------|
   |không có token|không gửi|
   |token sai     |token=abc|

Lấy theo phòng:

* lấy danh sách booking của phòng "tạm" với cookie <cookie>
* kiểm tra bị từ chối 401 hoặc 403 và không có dữ liệu khách

Lấy tất cả, không chọn phòng:

* lấy danh sách booking không kèm roomid với cookie <cookie>
* kiểm tra bị từ chối 401 hoặc 403 và không có dữ liệu khách

## 59. Khi roomid của danh sách chứa mã SQL

Gửi mã SQL thay cho số phòng phải bị từ chối, kể cả khi đã đăng nhập.

Tags: STT-59, S2, A3, P3, fail, loi-he-thong

* lấy danh sách booking của phòng "1 OR 1=1"
* kiểm tra status bằng "400"
* kiểm tra không có booking nào trong kết quả

## 64. Khi lấy danh sách không kèm roomid bằng token hợp lệ

Admin không chọn phòng thì danh sách phải có cả booking A.

Tags: STT-64, S3, A3, P4, success

* lấy danh sách booking không kèm roomid
* kiểm tra danh sách có booking "A" của phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
