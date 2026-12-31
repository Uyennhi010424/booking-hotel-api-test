# Trọn luồng và trạng thái booking

Kiểm tra trọn luồng đặt phòng và dữ liệu sau mỗi bước.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Tên trường gửi lên API: `firstname` là tên, `lastname` là họ, `phone` là điện thoại, `depositpaid` là đặt cọc.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.
- Booking `"mới"` là booking vừa đặt thành công gần nhất.

Tags: api, booking, R4

* đăng nhập admin
* tạo phòng tạm

## 60. Khi đặt phòng trọn luồng thành công

Đi từ xem phòng, đặt phòng đến đọc lại. Thông tin phải giống nhau ở mọi API.

Tags: STT-60, S1, A2, P1, success, smoke

Trước khi đặt, phòng còn trống:

* tra phòng "tạm"
* kiểm tra thông tin phòng "tạm" đầy đủ và đúng kiểu
* kiểm tra phòng "tạm" có đúng "0" booking
* tra phòng bận từ "ngày 10" đến "ngày 12"
* kiểm tra phòng "tạm" không có trong danh sách phòng bận

Khách đặt phòng:

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn

Admin đọc lại booking vừa đặt:

* đọc booking "mới"
* kiểm tra đọc đúng booking "mới" của phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn

Admin xem danh sách booking của phòng:

* lấy danh sách booking của phòng "tạm"
* kiểm tra danh sách có đúng "1" booking và đều của phòng "tạm"
* kiểm tra danh sách có booking "mới" của phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn

Lịch phòng và danh sách phòng bận đã cập nhật:

* kiểm tra phòng "tạm" có đúng "1" booking
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 10" đến "ngày 12"
* tra phòng bận từ "ngày 10" đến "ngày 12"
* kiểm tra phòng "tạm" có trong danh sách phòng bận

## 61. Khi yêu cầu bị từ chối thì dữ liệu không đổi

Ba yêu cầu sai liên tiếp: sai ngày, trùng lịch, sai tên. Booking của khách A vẫn giữ nguyên.

Tags: STT-61, S1, A2, P1, fail, R1, R2, R3

Khách A đã đặt phòng từ trước:

* tạo booking A ở phòng "tạm"
* ghi nhớ lịch và danh sách booking của phòng "tạm"

Yêu cầu 1, sai ngày (nhận và trả cùng ngày):

* đặt phòng "tạm" từ "ngày 20" đến "ngày 20" cho khách chuẩn
* kiểm tra bị từ chối 409 và phòng "tạm" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "tạm" không đổi

Yêu cầu 2, trùng lịch với khách A:

* đặt phòng "tạm" từ "ngày 11" đến "ngày 13" cho khách chuẩn
* kiểm tra bị từ chối 409 và phòng "tạm" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "tạm" không đổi

Yêu cầu 3, tên quá ngắn:

* đặt phòng "tạm" từ "ngày 20" đến "ngày 22" cho khách chuẩn nhưng "firstname" là "ab"
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "tạm" vẫn có "1" booking
* kiểm tra lịch và danh sách booking của phòng "tạm" không đổi

Sau cả ba lần, booking A vẫn còn nguyên:

* kiểm tra danh sách có booking "A" của phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn

## 62. Khi xóa booking thì đặt lại được

Người chưa đăng nhập không xóa được. Admin xóa xong thì phòng trống và đặt lại được.

Tags: STT-62, S2, A2, P2, success

Chưa đăng nhập thì không xóa được:

* tạo booking A ở phòng "tạm"
* xóa booking "A" khi chưa đăng nhập
* kiểm tra lỗi "403" và phòng "tạm" vẫn có "1" booking

Admin xóa thì được, phòng trống trở lại:

* xóa booking "A"
* kiểm tra phòng "tạm" có đúng "0" booking

Đặt lại đúng khoảng ngày đó:

* đặt phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "1" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
