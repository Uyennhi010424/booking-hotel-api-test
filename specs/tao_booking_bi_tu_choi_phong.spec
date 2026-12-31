# Tạo booking bị từ chối do phòng không khả dụng

Kiểm tra hệ thống không cho hai khách đặt cùng một phòng trong cùng thời gian.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Trường `roomid` gửi lên API là số phòng, `bookingid` là mã booking.
- `không gửi` là bỏ hẳn trường đó khỏi yêu cầu.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.

Tags: api, booking, fail, R2

* đăng nhập admin
* tạo phòng tạm
* tạo booking A ở phòng "tạm"

## 12. Khi khoảng mới giao với booking A

Chỉ cần trùng một đêm với khách A là phải bị từ chối. Dòng cuối là khách A gửi lại đúng yêu cầu đã gửi.

Tags: STT-12, S1, A2, P1

   |trường hợp              |ngày nhận|ngày trả|họ        |tên |
   |------------------------|---------|--------|----------|----|
   |trùng                   |ngày 10  |ngày 15 |Nguyen Van|Binh|
   |nằm trong               |ngày 11  |ngày 13 |Nguyen Van|Binh|
   |bao trùm                |ngày 9   |ngày 16 |Nguyen Van|Binh|
   |cắt đầu                 |ngày 8   |ngày 12 |Nguyen Van|Binh|
   |cắt cuối                |ngày 13  |ngày 18 |Nguyen Van|Binh|
   |chỉ trùng đêm đầu của A |ngày 9   |ngày 11 |Nguyen Van|Binh|
   |chỉ trùng đêm cuối của A|ngày 14  |ngày 16 |Nguyen Van|Binh|
   |1 đêm, là đêm đầu của A |ngày 10  |ngày 11 |Nguyen Van|Binh|
   |1 đêm, là đêm cuối của A|ngày 14  |ngày 15 |Nguyen Van|Binh|
   |gửi lại y nguyên body A |ngày 10  |ngày 15 |Trần Thị  |Mai |

* đặt phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách <họ> <tên>
* kiểm tra bị từ chối 409 và phòng "tạm" vẫn có "1" booking

## 13. Khi gửi kèm bookingid của chính booking đang trùng

Gửi kèm mã booking của khách A cũng không được phép đặt đè lên lịch của khách A.

Tags: STT-13, S1, A2, P1, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn kèm mã booking "A"
* kiểm tra bị từ chối 409 và phòng "tạm" vẫn có "1" booking

## 14. Khi roomid không tồn tại

Không thể đặt một phòng không có thật.

Tags: STT-14, S2, A2, P2, loi-he-thong

* đặt phòng "999999" từ "ngày 18" đến "ngày 20" cho khách chuẩn
* kiểm tra status thuộc "4xx"
* kiểm tra không tạo booking

## 15. Khi thiếu roomid hoặc roomid không dương

Số phòng bắt buộc phải có và từ 1 trở lên.

Tags: STT-15, S3, A2, P3

   |trường hợp|số phòng |
   |----------|---------|
   |không gửi |không gửi|
   |bằng 0    |0        |
   |số âm     |-1       |

* đặt phòng <số phòng> từ "ngày 18" đến "ngày 20" cho khách chuẩn
* kiểm tra bị từ chối 400 với lỗi "must be greater than or equal to 1" và phòng "tạm" vẫn có "1" booking

## 16. Khi bị từ chối do trùng lịch thì có thông báo

Khách cần biết vì sao không đặt được, nên lỗi trùng lịch phải kèm thông báo.

Tags: STT-16, S3, A2, P3, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra status bằng "409"
* kiểm tra có thông báo lỗi
* kiểm tra phòng "tạm" có đúng "1" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
