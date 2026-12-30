# Tra cứu phòng và lịch phòng

Kiểm tra việc xem thông tin phòng và lịch đã đặt của phòng.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.

Tags: api, booking

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"

## 40. Khi tra phòng tồn tại

Phòng có thật thì trả về đủ thông tin.

Tags: STT-40, S1, A2, P1, success

   |phong|
   |-----|
   |1    |
   |2    |
   |3    |

* tra phòng <phong>
* kiểm tra thông tin phòng <phong> đầy đủ và đúng kiểu

## 41. Khi tra phòng không tồn tại

Phòng không có thật thì báo không tìm thấy.

Tags: STT-41, S3, A2, P3, fail, loi-he-thong

   |phong |
   |------|
   |999999|
   |0     |

* tra phòng <phong>
* kiểm tra status bằng "404"
* kiểm tra không có dữ liệu phòng

## 42. Khi id phòng sai định dạng

Số phòng phải là số nguyên dương.

Tags: STT-42, S3, A2, P3, fail

   |phong|
   |-----|
   |abc  |
   |1.5  |
   |-1   |

* tra phòng <phong>
* kiểm tra status thuộc "4xx"
* kiểm tra không có dữ liệu phòng

## 43. Khi xem lịch phòng chưa có booking

Phòng mới tạo thì lịch trống.

Tags: STT-43, S3, A2, P3, success

* kiểm tra phòng "${:SC_roomId}" có đúng "0" booking

## 44. Khi xem lịch phòng có nhiều booking

Lịch phòng hiện đủ các khoảng ngày đã đặt và không lộ tên khách.

Tags: STT-44, S1, A2, P1, success

* tạo booking A ở phòng "${:SC_roomId}"
* đặt thành công phòng "${:SC_roomId}" từ "ngày 18" đến "ngày 20" và lưu bookingId vào biến ":SC_bookingB"
* kiểm tra phòng "${:SC_roomId}" có đúng "2" booking
* kiểm tra không có tên khách
* kiểm tra không có email và phone
* kiểm tra lịch phòng "${:SC_roomId}" có khoảng từ "ngày 10" đến "ngày 15"
* kiểm tra lịch phòng "${:SC_roomId}" có khoảng từ "ngày 18" đến "ngày 20"

## 45. Khi xem lịch phòng không tồn tại

Phòng không có thật thì trả lịch trống hoặc báo không tìm thấy, không được có booking nào.

Tags: STT-45, S3, A3, P4, success

* xem lịch phòng "999999"
* kiểm tra status thuộc "200 hoặc 404"
* kiểm tra không có booking nào trong kết quả

## 46. Khi roomid của lịch bị thiếu hoặc là chữ

Xem lịch phải có số phòng hợp lệ.

Tags: STT-46, S3, A2, P3, fail, loi-he-thong

   |dangSai      |roomid  |
   |-------------|--------|
   |thiếu roomid |__SKIP__|
   |roomid là chữ|abc     |

* tạo booking A ở phòng "${:SC_roomId}"
* xem lịch phòng <roomid>
* kiểm tra status bằng "400"

## 47. Khi roomid của lịch chứa mã SQL

Gửi mã SQL thay cho số phòng phải bị từ chối, không được lộ lịch của phòng khác.

Tags: STT-47, S1, A1, P0, fail, loi-he-thong

* tạo booking A ở phòng "${:SC_roomId}"
* xem lịch phòng "1 OR 1=1"
* kiểm tra status bằng "400"
* kiểm tra không có booking nào trong kết quả

## 48. Khi khoảng tra bao trọn booking A

Phòng đã có khách trong khoảng này nên phải nằm trong danh sách bận, đúng một lần.

Tags: STT-48, S2, A2, P2, success

   |checkIn|checkOut|
   |-------|--------|
   |ngày 10|ngày 15 |
   |ngày 9 |ngày 16 |

* tạo booking A ở phòng "${:SC_roomId}"
* tra phòng bận từ <checkIn> đến <checkOut>
* kiểm tra phòng "${:SC_roomId}" có trong danh sách phòng bận
* kiểm tra danh sách phòng bận gồm các số phòng không lặp

## 49. Khi khoảng tra chỉ giao một phần booking A

Chỉ cần bận một đêm trong khoảng tra là phòng phải nằm trong danh sách bận.

Tags: STT-49, S2, A2, P2, success, loi-he-thong

   |checkIn|checkOut|
   |-------|--------|
   |ngày 11|ngày 13 |
   |ngày 8 |ngày 12 |
   |ngày 13|ngày 18 |

* tạo booking A ở phòng "${:SC_roomId}"
* tra phòng bận từ <checkIn> đến <checkOut>
* kiểm tra phòng "${:SC_roomId}" có trong danh sách phòng bận

## 50. Khi khoảng tra không chạm booking A

Phòng còn trống trong khoảng này nên không được báo bận.

Tags: STT-50, S2, A2, P2, success

   |checkIn|checkOut|
   |-------|--------|
   |ngày 5 |ngày 8  |
   |ngày 18|ngày 20 |
   |ngày 8 |ngày 10 |
   |ngày 15|ngày 17 |

* tạo booking A ở phòng "${:SC_roomId}"
* tra phòng bận từ <checkIn> đến <checkOut>
* kiểm tra phòng "${:SC_roomId}" không có trong danh sách phòng bận

## 51. Khi tra phòng bận thiếu ngày hoặc ngày sai dạng

Phải có đủ hai ngày và đúng dạng năm-tháng-ngày.

Tags: STT-51, S3, A2, P3, fail, loi-he-thong

   |dangSai        |checkIn |checkOut|
   |---------------|--------|--------|
   |thiếu checkin  |__SKIP__|ngày 15 |
   |thiếu checkout |ngày 10 |__SKIP__|
   |checkin là chữ |abc     |ngày 15 |
   |checkout là chữ|ngày 10 |abc     |

* tra phòng bận từ <checkIn> đến <checkOut>
* kiểm tra status bằng "400"

## 52. Khi tra phòng bận với ngày trả không sau ngày nhận

Khoảng ngày vô lý thì phải báo lỗi.

Tags: STT-52, S3, A2, P3, fail, loi-he-thong

   |checkIn|checkOut|
   |-------|--------|
   |ngày 10|ngày 10 |
   |ngày 10|ngày 9  |

* tra phòng bận từ <checkIn> đến <checkOut>
* kiểm tra status bằng "400"

## 53. Khi gửi token sai tới API công khai

API công khai không cần đăng nhập nên token sai không được ảnh hưởng kết quả.

Tags: STT-53, S3, A2, P3, success

* tạo booking A ở phòng "${:SC_roomId}"
* dùng token sai cho lần gọi tiếp theo
* tra phòng "${:SC_roomId}"
* kiểm tra thông tin phòng "${:SC_roomId}" đầy đủ và đúng kiểu
* dùng token sai cho lần gọi tiếp theo
* kiểm tra phòng "${:SC_roomId}" có đúng "1" booking
* dùng token sai cho lần gọi tiếp theo
* tra phòng bận từ "ngày 10" đến "ngày 15"
* kiểm tra phòng "${:SC_roomId}" có trong danh sách phòng bận
* dùng token sai cho lần gọi tiếp theo
* đặt phòng "${:SC_roomId}" từ "ngày 18" đến "ngày 20" cho khách chuẩn
* kiểm tra đặt phòng "${:SC_roomId}" từ "ngày 18" đến "ngày 20" thành công cho khách chuẩn

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
