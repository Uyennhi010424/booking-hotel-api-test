# Tạo booking bị từ chối do request sai

Kiểm tra hệ thống từ chối cách gọi API sai: sai phương thức, sai header, sai cú pháp hoặc sai kiểu dữ liệu.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Tên trường gửi lên API: `firstname` là tên, `lastname` là họ, `phone` là điện thoại, `depositpaid` là đặt cọc, `roomid` là số phòng, `bookingdates` là ngày nhận và ngày trả.
- `không gửi` là bỏ hẳn phần đó, `để trống` là gửi nội dung rỗng.
- `{phòng tạm}` và `{booking A}` được thay bằng mã thật khi chạy. Booking A là booking tạo trước ở phòng tạm.

Tags: api, booking, fail

* đăng nhập admin
* tạo phòng tạm

## 34. Khi dùng sai HTTP method

API không hỗ trợ PATCH nên phải từ chối và giữ nguyên dữ liệu.

Tags: STT-34, S3, A2, P3

   |api              |đường dẫn                                                      |
   |-----------------|---------------------------------------------------------------|
   |tra phòng        |/api/room/{phòng tạm}                                          |
   |lịch của phòng   |/api/booking/summary?roomid={phòng tạm}                        |
   |phòng bận        |/api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-15|
   |tạo booking      |/api/booking                                                   |
   |đọc một booking  |/api/booking/{booking A}                                       |
   |danh sách booking|/api/booking?roomid={phòng tạm}                                |

Ghi nhớ dữ liệu ban đầu:

* tạo booking A ở phòng "tạm"
* ghi nhớ thông tin phòng "tạm"
* ghi nhớ lịch và danh sách booking của phòng "tạm"

Gọi sai method:

* admin gửi "PATCH" đến <đường dẫn> để đổi tên khách thành "Doi Ten"
* kiểm tra lỗi "405" và phòng "tạm" vẫn có "1" booking

Dữ liệu vẫn như ban đầu:

* kiểm tra thông tin phòng "tạm" không đổi
* kiểm tra lịch và danh sách booking của phòng "tạm" không đổi

## 35. Khi Content-Type thiếu hoặc sai

API chỉ nhận dữ liệu JSON.

Tags: STT-35, S3, A2, P3

   |trường hợp  |Content-Type|
   |------------|------------|
   |không gửi   |không gửi   |
   |gửi dạng chữ|text/plain  |

* thêm header "Content-Type" là <Content-Type>
* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "415" và phòng "tạm" vẫn có "0" booking

## 36. Khi body rỗng hoặc JSON sai cú pháp

Dữ liệu gửi lên bị trống hoặc bị cắt giữa chừng.

Tags: STT-36, S3, A2, P3

   |trường hợp    |body      |
   |--------------|----------|
   |rỗng          |để trống  |
   |thiếu phần sau|{"roomid":|

* gửi yêu cầu đặt phòng với body <body>
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

## 37. Khi field sai kiểu dữ liệu

Gửi chữ vào trường cần số, đúng/sai hoặc nhóm ngày.

Tags: STT-37, S3, A2, P3

   |trường      |
   |------------|
   |roomid      |
   |depositpaid |
   |bookingdates|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng <trường> là "abc"
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

## 38. Khi kiểu gần đúng bị ép ngầm

Hệ thống không được tự làm tròn số phòng hoặc tự đổi số thành tên.

Tags: STT-38, S3, A2, P3, loi-he-thong

   |trường   |giá trị      |
   |---------|-------------|
   |roomid   |{phòng tạm}.5|
   |firstname|12345        |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng <trường> là số <giá trị>
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

## 39. Khi client yêu cầu Accept: application/xml

Hệ thống báo không hỗ trợ XML thì cũng không được lưu booking.

Tags: STT-39, S2, A2, P2, loi-he-thong

* thêm header "Accept" là "application/xml"
* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "406" và phòng "tạm" vẫn có "0" booking

## 65. Khi GET với Accept: application/xml

Hệ thống chỉ trả dữ liệu dạng JSON, nên yêu cầu XML phải bị từ chối.

Tags: STT-65, S3, A2, P3

* tra phòng "1" và yêu cầu trả về XML
* kiểm tra status bằng "406"

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
