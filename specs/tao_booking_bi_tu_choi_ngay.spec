# Tạo booking bị từ chối do thời gian lưu trú

Kiểm tra hệ thống không nhận ngày thiếu, ngày sai hoặc ngày trả không sau ngày nhận.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.

Tags: api, booking, fail, R1

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"

## 17. Khi thiếu ngày nhận hoặc ngày trả

Phải có đủ cả ngày nhận và ngày trả.

Tags: STT-17, S2, A2, P2

   |dangThu            |checkIn |checkOut|
   |-------------------|--------|--------|
   |không gửi ngày nhận|__SKIP__|ngày 12 |
   |không gửi ngày trả |ngày 10 |__SKIP__|
   |ngày nhận null     |__NULL__|ngày 12 |
   |ngày trả null      |ngày 10 |__NULL__|
   |ngày nhận rỗng     |        |ngày 12 |
   |ngày trả rỗng      |ngày 10 |        |

* đặt phòng "${:SC_roomId}" từ <checkIn> đến <checkOut> cho khách chuẩn
* kiểm tra bị từ chối 400 với lỗi "must not be null" và phòng "${:SC_roomId}" vẫn có "0" booking

## 18. Khi thiếu cả object bookingdates

Không gửi phần ngày ở thì phải báo lỗi dữ liệu, không được lỗi máy chủ.

Tags: STT-18, S2, A2, P2, loi-he-thong

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "bookingdates" là "__SKIP__"
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

## 19. Khi ngày trả không sau ngày nhận

Phải ở ít nhất một đêm.

Tags: STT-19, S2, A2, P2

   |checkIn|checkOut|
   |-------|--------|
   |ngày 10|ngày 10 |
   |ngày 10|ngày 9  |

* đặt phòng "${:SC_roomId}" từ <checkIn> đến <checkOut> cho khách chuẩn
* kiểm tra bị từ chối 400 hoặc 409 và phòng "${:SC_roomId}" vẫn có "0" booking

## 20. Khi ngày sai định dạng hoặc không tồn tại

Ngày phải có thật và viết theo dạng năm-tháng-ngày.

Tags: STT-20, S3, A2, P3

   |checkIn   |
   |----------|
   |2027-02-30|
   |30/12/2027|
   |30-12-2027|
   |abc       |

* đặt phòng "${:SC_roomId}" từ <checkIn> đến "ngày 12" cho khách chuẩn
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
