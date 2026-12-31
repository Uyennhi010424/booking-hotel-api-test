# Tạo booking bị từ chối do thời gian lưu trú

Kiểm tra hệ thống không nhận ngày thiếu, ngày sai hoặc ngày trả không sau ngày nhận.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Trường `bookingdates` gửi lên API gồm ngày nhận và ngày trả.
- `không gửi` là bỏ hẳn trường đó, `gửi null` là gửi giá trị null, `để trống` là gửi chuỗi rỗng.

Tags: api, booking, fail, R1

* đăng nhập admin
* tạo phòng tạm

## 17. Khi thiếu ngày nhận hoặc ngày trả

Phải có đủ cả ngày nhận và ngày trả.

Tags: STT-17, S2, A2, P2

   |trường hợp         |ngày nhận|ngày trả |
   |-------------------|---------|---------|
   |không gửi ngày nhận|không gửi|ngày 12  |
   |không gửi ngày trả |ngày 10  |không gửi|
   |ngày nhận gửi null |gửi null |ngày 12  |
   |ngày trả gửi null  |ngày 10  |gửi null |
   |ngày nhận để trống |để trống |ngày 12  |
   |ngày trả để trống  |ngày 10  |để trống |

* đặt phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn
* kiểm tra bị từ chối 400 với lỗi "must not be null" và phòng "tạm" vẫn có "0" booking

## 18. Khi thiếu cả object bookingdates

Không gửi phần ngày ở thì phải báo lỗi dữ liệu, không được lỗi máy chủ.

Tags: STT-18, S2, A2, P2, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng không gửi "bookingdates"
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

## 19. Khi ngày trả không sau ngày nhận

Phải ở ít nhất một đêm.

Tags: STT-19, S2, A2, P2

   |trường hợp              |ngày nhận|ngày trả|
   |------------------------|---------|--------|
   |cùng ngày               |ngày 10  |ngày 10 |
   |ngày trả trước ngày nhận|ngày 10  |ngày 9  |

* đặt phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn
* kiểm tra bị từ chối 400 hoặc 409 và phòng "tạm" vẫn có "0" booking

## 20. Khi ngày sai định dạng hoặc không tồn tại

Ngày phải có thật và viết theo dạng năm-tháng-ngày.

Tags: STT-20, S3, A2, P3

   |trường hợp         |ngày nhận |
   |-------------------|----------|
   |ngày không có thật |2027-02-30|
   |viết ngày/tháng/năm|30/12/2027|
   |viết ngày-tháng-năm|30-12-2027|
   |là chữ             |abc       |

* đặt phòng "tạm" từ <ngày nhận> đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
