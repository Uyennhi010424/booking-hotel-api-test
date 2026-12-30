# Đọc lại booking và quyền truy cập

Kiểm tra ai được xem thông tin booking: admin xem được, người lạ thì không.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.

Tags: api, booking

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"
* tạo booking A ở phòng "${:SC_roomId}"

## 54. Khi đọc booking theo id bằng token hợp lệ

Admin đọc lại được đúng thông tin đã gửi. Hệ thống không trả email và điện thoại.

Tags: STT-54, S2, A3, P3, success

* đọc booking theo id ":SC_bookingA"
* kiểm tra đọc đúng booking ":SC_bookingA" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra không có email và phone

## 55. Khi đọc booking không có token hoặc token sai

Người chưa đăng nhập hoặc dùng token giả không xem được booking của khách.

Tags: STT-55, S1, A1, P0, fail

   |cookie   |
   |---------|
   |__SKIP__ |
   |token=abc|

* đọc booking theo id ":SC_bookingA" với cookie <cookie>
* kiểm tra bị từ chối 401 hoặc 403 và không có dữ liệu khách

## 56. Khi id booking không tồn tại hoặc là chữ

Mã booking không có thật thì báo không tìm thấy.

Tags: STT-56, S3, A3, P4, fail

   |bookingId|
   |---------|
   |999999   |
   |abc      |

* đọc booking theo id <bookingId>
* kiểm tra status bằng "404"

## 57. Khi lấy danh sách theo phòng bằng token hợp lệ

Phòng có 2 booking. Admin thấy đủ cả hai, đều của đúng phòng đã chọn và khớp với lịch phòng.

Tags: STT-57, S2, A3, P3, success

* đặt thành công phòng "${:SC_roomId}" từ "ngày 18" đến "ngày 20" và lưu bookingId vào biến ":SC_bookingB"
* lấy danh sách booking của phòng "${:SC_roomId}"
* kiểm tra danh sách có đúng "2" booking và đều của phòng "${:SC_roomId}"
* kiểm tra danh sách có booking ":SC_bookingA" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra danh sách có booking ":SC_bookingB" của phòng "${:SC_roomId}" từ "ngày 18" đến "ngày 20" cho khách chuẩn
* kiểm tra phòng "${:SC_roomId}" có đúng "2" booking
* kiểm tra lịch phòng "${:SC_roomId}" có khoảng từ "ngày 10" đến "ngày 15"
* kiểm tra lịch phòng "${:SC_roomId}" có khoảng từ "ngày 18" đến "ngày 20"

## 58. Khi lấy danh sách không có token hoặc token sai

Người chưa đăng nhập hoặc dùng token giả không lấy được danh sách booking.

Tags: STT-58, S1, A1, P0, fail

   |cookie   |
   |---------|
   |__SKIP__ |
   |token=abc|

* lấy danh sách booking của phòng "${:SC_roomId}" với cookie <cookie>
* kiểm tra bị từ chối 401 hoặc 403 và không có dữ liệu khách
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
* kiểm tra danh sách có booking ":SC_bookingA" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" cho khách chuẩn

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
