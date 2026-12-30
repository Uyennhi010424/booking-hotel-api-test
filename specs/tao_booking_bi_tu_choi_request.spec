# Tạo booking bị từ chối do request sai

Kiểm tra hệ thống từ chối cách gọi API sai: sai phương thức, sai header, sai cú pháp hoặc sai kiểu dữ liệu.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.

Tags: api, booking, fail

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"

## 34. Khi dùng sai HTTP method

API không hỗ trợ PATCH nên phải từ chối và giữ nguyên dữ liệu.

Tags: STT-34, S3, A2, P3

   |api              |duongDan                                                       |
   |-----------------|---------------------------------------------------------------|
   |tra phòng        |/api/room/${:SC_roomId}                                        |
   |lịch của phòng   |/api/booking/summary?roomid=${:SC_roomId}                      |
   |phòng bận        |/api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-15|
   |tạo booking      |/api/booking                                                   |
   |đọc một booking  |/api/booking/${:SC_bookingA}                                   |
   |danh sách booking|/api/booking?roomid=${:SC_roomId}                              |

* tạo booking A ở phòng "${:SC_roomId}"
* ghi nhớ thông tin phòng "${:SC_roomId}"
* ghi nhớ lịch và danh sách booking của phòng "${:SC_roomId}"
* thêm header "Cookie" là "token=${:SC_token}"
* đặt trường body "firstname" kiểu "chuỗi" là "Doi Ten"
* gửi "PATCH" đến <duongDan>
* kiểm tra lỗi "405" và phòng "${:SC_roomId}" vẫn có "1" booking
* kiểm tra thông tin phòng "${:SC_roomId}" không đổi
* kiểm tra lịch và danh sách booking của phòng "${:SC_roomId}" không đổi

## 35. Khi Content-Type thiếu hoặc sai

API chỉ nhận dữ liệu JSON.

Tags: STT-35, S3, A2, P3

   |contentType|
   |-----------|
   |__SKIP__   |
   |text/plain |

* thêm header "Content-Type" là <contentType>
* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "415" và phòng "${:SC_roomId}" vẫn có "0" booking

## 36. Khi body rỗng hoặc JSON sai cú pháp

Dữ liệu gửi lên bị trống hoặc bị cắt giữa chừng.

Tags: STT-36, S3, A2, P3

   |dangSai       |body      |
   |--------------|----------|
   |rỗng          |          |
   |thiếu phần sau|{"roomid":|

* dùng body thô <body>
* gửi yêu cầu đặt phòng
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

## 37. Khi field sai kiểu dữ liệu

Gửi chữ vào trường cần số, đúng/sai hoặc nhóm ngày.

Tags: STT-37, S3, A2, P3

   |truong      |
   |------------|
   |roomid      |
   |depositpaid |
   |bookingdates|

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng <truong> là "abc"
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

## 38. Khi kiểu gần đúng bị ép ngầm

Hệ thống không được tự làm tròn số phòng hoặc tự đổi số thành tên.

Tags: STT-38, S3, A2, P3, loi-he-thong

   |truong   |giaTri         |
   |---------|---------------|
   |roomid   |${:SC_roomId}.5|
   |firstname|12345          |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng trường <truong> kiểu "json" là <giaTri>
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

## 39. Khi client yêu cầu Accept: application/xml

Hệ thống báo không hỗ trợ XML thì cũng không được lưu booking.

Tags: STT-39, S2, A2, P2, loi-he-thong

* thêm header "Accept" là "application/xml"
* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "406" và phòng "${:SC_roomId}" vẫn có "0" booking

## 65. Khi GET với Accept: application/xml

Hệ thống chỉ trả dữ liệu dạng JSON, nên yêu cầu XML phải bị từ chối.

Tags: STT-65, S3, A2, P3

* tra phòng "1" và yêu cầu trả về XML
* kiểm tra status bằng "406"

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
