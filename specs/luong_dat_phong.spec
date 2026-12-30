# Trọn luồng và trạng thái booking

Kiểm tra trọn luồng đặt phòng và dữ liệu sau mỗi bước.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.

Tags: api, booking, R4

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"

## 60. Khi đặt phòng trọn luồng thành công

Đi từ xem phòng, đặt phòng đến đọc lại. Thông tin phải giống nhau ở mọi API.

Tags: STT-60, S1, A2, P1, success, smoke

* tra phòng "${:SC_roomId}"
* kiểm tra thông tin phòng "${:SC_roomId}" đầy đủ và đúng kiểu
* kiểm tra phòng "${:SC_roomId}" có đúng "0" booking
* tra phòng bận từ "ngày 10" đến "ngày 12"
* kiểm tra phòng "${:SC_roomId}" không có trong danh sách phòng bận
* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" thành công cho khách chuẩn
* đọc booking theo id ":SC_bookingId"
* kiểm tra đọc đúng booking ":SC_bookingId" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* lấy danh sách booking của phòng "${:SC_roomId}"
* kiểm tra danh sách có đúng "1" booking và đều của phòng "${:SC_roomId}"
* kiểm tra danh sách có booking ":SC_bookingId" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra phòng "${:SC_roomId}" có đúng "1" booking
* kiểm tra lịch phòng "${:SC_roomId}" có khoảng từ "ngày 10" đến "ngày 12"
* tra phòng bận từ "ngày 10" đến "ngày 12"
* kiểm tra phòng "${:SC_roomId}" có trong danh sách phòng bận

## 61. Khi yêu cầu bị từ chối thì dữ liệu không đổi

Ba yêu cầu sai liên tiếp: sai ngày, trùng lịch, sai tên. Booking của khách A vẫn giữ nguyên.

Tags: STT-61, S1, A2, P1, fail, R1, R2, R3

* tạo booking A ở phòng "${:SC_roomId}"
* ghi nhớ lịch và danh sách booking của phòng "${:SC_roomId}"
* đặt phòng "${:SC_roomId}" từ "ngày 20" đến "ngày 20" cho khách chuẩn
* kiểm tra bị từ chối 409 và phòng "${:SC_roomId}" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "${:SC_roomId}" không đổi
* đặt phòng "${:SC_roomId}" từ "ngày 11" đến "ngày 13" cho khách chuẩn
* kiểm tra bị từ chối 409 và phòng "${:SC_roomId}" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "${:SC_roomId}" không đổi
* đặt phòng "${:SC_roomId}" từ "ngày 20" đến "ngày 22" cho khách chuẩn nhưng "firstname" là "ab"
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "${:SC_roomId}" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "${:SC_roomId}" không đổi
* kiểm tra danh sách có booking ":SC_bookingA" của phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" cho khách chuẩn

## 62. Khi xóa booking thì đặt lại được

Người chưa đăng nhập không xóa được. Admin xóa xong thì phòng trống và đặt lại được.

Tags: STT-62, S2, A2, P2, success

* tạo booking A ở phòng "${:SC_roomId}"
* xóa đặt phòng với bookingId là ":SC_bookingA" khi chưa đăng nhập
* kiểm tra lỗi "403" và phòng "${:SC_roomId}" vẫn có "1" booking
* xóa đặt phòng với bookingId là ":SC_bookingA"
* kiểm tra phòng "${:SC_roomId}" có đúng "0" booking
* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 15" thành công cho khách chuẩn
* kiểm tra phòng "${:SC_roomId}" có đúng "1" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
