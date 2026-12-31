# Tra cứu phòng và lịch phòng

Kiểm tra việc xem thông tin phòng và lịch đã đặt của phòng.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.
- Booking B là booking thứ hai ở phòng tạm, chỉ có ở scenario 44.

Tags: api, booking

* đăng nhập admin
* tạo phòng tạm

## 40. Khi tra phòng tồn tại

Phòng có thật thì trả về đủ thông tin.

Tags: STT-40, S1, A2, P1, success

   |số phòng|
   |--------|
   |1       |
   |2       |
   |3       |

* tra phòng <số phòng>
* kiểm tra thông tin phòng <số phòng> đầy đủ và đúng kiểu

## 41. Khi tra phòng không tồn tại

Phòng không có thật thì báo không tìm thấy.

Tags: STT-41, S3, A2, P3, fail, loi-he-thong

   |trường hợp      |số phòng|
   |----------------|--------|
   |số không có thật|999999  |
   |bằng 0          |0       |

* tra phòng <số phòng>
* kiểm tra status bằng "404"
* kiểm tra không có dữ liệu phòng

## 42. Khi id phòng sai định dạng

Số phòng phải là số nguyên dương.

Tags: STT-42, S3, A2, P3, fail

   |trường hợp|số phòng|
   |----------|--------|
   |là chữ    |abc     |
   |số lẻ     |1.5     |
   |số âm     |-1      |

* tra phòng <số phòng>
* kiểm tra status thuộc "4xx"
* kiểm tra không có dữ liệu phòng

## 43. Khi xem lịch phòng chưa có booking

Phòng mới tạo thì lịch trống.

Tags: STT-43, S3, A2, P3, success

* kiểm tra phòng "tạm" có đúng "0" booking

## 44. Khi xem lịch phòng có nhiều booking

Lịch phòng hiện đủ các khoảng ngày đã đặt và không lộ tên khách.

Tags: STT-44, S1, A2, P1, success

* tạo booking A ở phòng "tạm"
* tạo booking B ở phòng "tạm" từ "ngày 18" đến "ngày 20"
* kiểm tra phòng "tạm" có đúng "2" booking
* kiểm tra không có tên khách
* kiểm tra không có email và phone
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 10" đến "ngày 15"
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 18" đến "ngày 20"

## 45. Khi xem lịch phòng không tồn tại

Phòng không có thật thì trả lịch trống hoặc báo không tìm thấy, không được có booking nào.

Tags: STT-45, S3, A3, P4, success

* xem lịch phòng "999999"
* kiểm tra status thuộc "200 hoặc 404"
* kiểm tra không có booking nào trong kết quả

## 46. Khi roomid của lịch bị thiếu hoặc là chữ

Xem lịch phải có số phòng hợp lệ.

Tags: STT-46, S3, A2, P3, fail, loi-he-thong

   |trường hợp   |số phòng |
   |-------------|---------|
   |thiếu roomid |không gửi|
   |roomid là chữ|abc      |

* tạo booking A ở phòng "tạm"
* xem lịch phòng <số phòng>
* kiểm tra status bằng "400"

## 47. Khi roomid của lịch chứa mã SQL

Gửi mã SQL thay cho số phòng phải bị từ chối, không được lộ lịch của phòng khác.

Tags: STT-47, S1, A1, P0, fail, loi-he-thong

* tạo booking A ở phòng "tạm"
* xem lịch phòng "1 OR 1=1"
* kiểm tra status bằng "400"
* kiểm tra không có booking nào trong kết quả

## 48. Khi khoảng tra bao trọn booking A

Phòng đã có khách trong khoảng này nên phải nằm trong danh sách bận, đúng một lần.

Tags: STT-48, S2, A2, P2, success

   |trường hợp      |ngày nhận|ngày trả|
   |----------------|---------|--------|
   |trùng khít với A|ngày 10  |ngày 15 |
   |bao trùm A      |ngày 9   |ngày 16 |

* tạo booking A ở phòng "tạm"
* tra phòng bận từ <ngày nhận> đến <ngày trả>
* kiểm tra phòng "tạm" có trong danh sách phòng bận
* kiểm tra danh sách phòng bận gồm các số phòng không lặp

## 49. Khi khoảng tra chỉ giao một phần booking A

Chỉ cần bận một đêm trong khoảng tra là phòng phải nằm trong danh sách bận.

Tags: STT-49, S2, A2, P2, success, loi-he-thong

   |trường hợp           |ngày nhận|ngày trả|
   |---------------------|---------|--------|
   |nằm trong A          |ngày 11  |ngày 13 |
   |trùng phần đầu của A |ngày 8   |ngày 12 |
   |trùng phần cuối của A|ngày 13  |ngày 18 |

* tạo booking A ở phòng "tạm"
* tra phòng bận từ <ngày nhận> đến <ngày trả>
* kiểm tra phòng "tạm" có trong danh sách phòng bận

## 50. Khi khoảng tra không chạm booking A

Phòng còn trống trong khoảng này nên không được báo bận.

Tags: STT-50, S2, A2, P2, success

   |trường hợp                |ngày nhận|ngày trả|
   |--------------------------|---------|--------|
   |trước khi A đến           |ngày 5   |ngày 8  |
   |sau khi A đi              |ngày 18  |ngày 20 |
   |trả phòng đúng ngày A đến |ngày 8   |ngày 10 |
   |nhận phòng đúng ngày A trả|ngày 15  |ngày 17 |

* tạo booking A ở phòng "tạm"
* tra phòng bận từ <ngày nhận> đến <ngày trả>
* kiểm tra phòng "tạm" không có trong danh sách phòng bận

## 51. Khi tra phòng bận thiếu ngày hoặc ngày sai dạng

Phải có đủ hai ngày và đúng dạng năm-tháng-ngày.

Tags: STT-51, S3, A2, P3, fail, loi-he-thong

   |trường hợp      |ngày nhận|ngày trả |
   |----------------|---------|---------|
   |thiếu ngày nhận |không gửi|ngày 15  |
   |thiếu ngày trả  |ngày 10  |không gửi|
   |ngày nhận là chữ|abc      |ngày 15  |
   |ngày trả là chữ |ngày 10  |abc      |

* tra phòng bận từ <ngày nhận> đến <ngày trả>
* kiểm tra status bằng "400"

## 52. Khi tra phòng bận với ngày trả không sau ngày nhận

Khoảng ngày vô lý thì phải báo lỗi.

Tags: STT-52, S3, A2, P3, fail, loi-he-thong

   |trường hợp              |ngày nhận|ngày trả|
   |------------------------|---------|--------|
   |cùng ngày               |ngày 10  |ngày 10 |
   |ngày trả trước ngày nhận|ngày 10  |ngày 9  |

* tra phòng bận từ <ngày nhận> đến <ngày trả>
* kiểm tra status bằng "400"

## 53. Khi gửi token sai tới API công khai

API công khai không cần đăng nhập nên token sai không được ảnh hưởng kết quả.

Tags: STT-53, S3, A2, P3, success

Chuẩn bị:

* tạo booking A ở phòng "tạm"

Xem thông tin phòng:

* dùng token sai cho lần gọi tiếp theo
* tra phòng "tạm"
* kiểm tra thông tin phòng "tạm" đầy đủ và đúng kiểu

Xem lịch phòng:

* dùng token sai cho lần gọi tiếp theo
* kiểm tra phòng "tạm" có đúng "1" booking

Tra phòng bận:

* dùng token sai cho lần gọi tiếp theo
* tra phòng bận từ "ngày 10" đến "ngày 15"
* kiểm tra phòng "tạm" có trong danh sách phòng bận

Đặt phòng:

* dùng token sai cho lần gọi tiếp theo
* đặt phòng "tạm" từ "ngày 18" đến "ngày 20" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 18" đến "ngày 20" cho khách chuẩn

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
