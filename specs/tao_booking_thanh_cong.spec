# Tạo booking thành công

Kiểm tra khách đặt được phòng khi phòng còn trống và thông tin hợp lệ.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- `{64 chữ a}` nghĩa là chữ a lặp lại 64 lần.
- Booking A là booking được tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.
- Booking `"mới"` là booking vừa đặt thành công gần nhất.

Tags: api, booking, success, R1, R2, R3, R4

* đăng nhập admin
* tạo phòng tạm

## 1. Khi phòng còn trống và thông tin hợp lệ

Khách đặt phòng trống, có hoặc không đặt cọc, đều phải thành công.

Tags: STT-01, S1, A2, P1, smoke

   |trường hợp   |ngày nhận|ngày trả|đặt cọc|
   |-------------|---------|--------|-------|
   |có đặt cọc   |ngày 10  |ngày 12 |true   |
   |không đặt cọc|ngày 10  |ngày 12 |false  |

* đặt phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn với đặt cọc <đặt cọc>
* kiểm tra đặt thành công phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn với đặt cọc <đặt cọc>

## 2. Khi phòng chưa có booking nào

Phòng mới tạo chưa có ai đặt. Sau khi đặt, lịch phòng tăng từ 0 lên 1 booking.

Tags: STT-02, S1, A2, P1

* kiểm tra phòng "tạm" có đúng "0" booking
* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "1" booking

## 3. Khi lưu trú 1 đêm rồi đặt tiếp từ đúng ngày trả

Khách sau nhận phòng đúng ngày khách trước trả thì cả hai đều đặt được.

Tags: STT-03, S2, A2, P2

* đặt phòng "tạm" từ "ngày 10" đến "ngày 11" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 11" cho khách chuẩn
* đặt phòng "tạm" từ "ngày 11" đến "ngày 12" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 11" đến "ngày 12" cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "2" booking

## 4. Khi khoảng mới không trùng booking A

Khách mới đến trước, đến sau, hoặc nhận phòng đúng ngày khách A trả, đều đặt được.

Tags: STT-04, S1, A2, P1

   |trường hợp                |ngày nhận|ngày trả|
   |--------------------------|---------|--------|
   |đến và đi trước A         |ngày 5   |ngày 8  |
   |đến sau khi A đi          |ngày 18  |ngày 20 |
   |nhận phòng đúng ngày A trả|ngày 15  |ngày 17 |

* tạo booking A ở phòng "tạm"
* đặt phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ <ngày nhận> đến <ngày trả> cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "2" booking

## 5. Khi ngày trả bằng ngày nhận của booking A

Khách mới trả phòng đúng ngày khách A đến. Ngày trả không tính là một đêm nên phải đặt được.

Tags: STT-05, S2, A2, P2, loi-he-thong

* tạo booking A ở phòng "tạm"
* đặt phòng "tạm" từ "ngày 8" đến "ngày 10" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm" từ "ngày 8" đến "ngày 10" cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "2" booking

## 6. Khi cùng ngày với A nhưng khác phòng

Hai khách ở cùng ngày nhưng khác phòng thì không ảnh hưởng nhau.

Tags: STT-06, S1, A2, P1

Đặt cùng ngày ở hai phòng:

* tạo booking A ở phòng "tạm"
* tạo thêm phòng tạm 2
* đặt phòng "tạm 2" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra đặt thành công phòng "tạm 2" từ "ngày 10" đến "ngày 15" cho khách chuẩn

Phòng thứ hai có booking mới:

* lấy danh sách booking của phòng "tạm 2"
* kiểm tra danh sách có booking "mới" của phòng "tạm 2" từ "ngày 10" đến "ngày 15" cho khách chuẩn

Phòng thứ nhất không bị ảnh hưởng:

* lấy danh sách booking của phòng "tạm"
* kiểm tra danh sách không có booking "mới"
* kiểm tra phòng "tạm" có đúng "1" booking
* kiểm tra lịch phòng "tạm" có khoảng từ "ngày 10" đến "ngày 15"

## 7. Khi thông tin khách ở đúng giá trị biên

Độ dài ngắn nhất và dài nhất cho phép: tên 3 và 18, họ 3 và 30, điện thoại 11 và 21 ký tự.

Tags: STT-07, S2, A2, P2

   |trường hợp         |họ                            |tên               |điện thoại           |
   |-------------------|------------------------------|------------------|---------------------|
   |tên 3 ký tự        |Trần Thị                      |Mai               |84900000002          |
   |tên 18 ký tự       |Trần Thị                      |Maianhthuyquynhchi|84900000002          |
   |họ 3 ký tự         |Ngo                           |Mai               |84900000002          |
   |họ 30 ký tự        |Nguyenhoangtranlephamvudangbui|Mai               |84900000002          |
   |điện thoại 11 ký tự|Trần Thị                      |Mai               |84900000002          |
   |điện thoại 21 ký tự|Trần Thị                      |Mai               |849000000020000000002|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ> <tên> có điện thoại <điện thoại>
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ> <tên>

## 8. Khi họ tên có dấu, dấu nháy, gạch nối

Tên người thật có dấu tiếng Việt, dấu nháy hoặc gạch nối phải được lưu đúng từng ký tự.

Tags: STT-08, S2, A2, P2

   |trường hợp     |họ      |tên   |
   |---------------|--------|------|
   |tên có gạch nối|Trần Thị|Anh-Tú|
   |họ có dấu      |Đỗ Thị  |Mai   |
   |họ có dấu nháy |O'Brien |Mai   |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ> <tên>
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ> <tên>

## 9. Khi họ tên chứa chuỗi kiểu tấn công

Họ tên chứa mã HTML hoặc SQL chỉ được lưu như chữ bình thường, không được chạy như lệnh.

Tags: STT-09, S1, A1, P0

   |trường hợp|họ tên           |
   |----------|-----------------|
   |mã HTML   |<b>x</b>         |
   |mã SQL    |x'); DROP TABLE--|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ tên> <họ tên>
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách <họ tên> <họ tên>
* kiểm tra phòng "tạm" có đúng "1" booking

## 10. Khi email hợp lệ theo nhiều dạng

Email đúng quy tắc, kể cả dài tối đa, phải được chấp nhận.

Tags: STT-10, S3, A2, P3

   |trường hợp          |email                                          |
   |--------------------|-----------------------------------------------|
   |có dấu chấm, gạch   |a.b-c_d@example.com                            |
   |có dấu cộng         |a+1@example.vn                                 |
   |tên miền nhiều cấp  |sv@abc.edu.vn                                  |
   |phần trước @ dài 64 |{64 chữ a}@example.com                         |
   |nhãn tên miền dài 63|a@{63 chữ b}.com                               |
   |cả địa chỉ dài 254  |{64 chữ a}@{63 chữ b}.{63 chữ c}.{57 chữ d}.com|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra đặt thành công phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn

## 11. Khi gửi thêm bookingid hoặc field lạ

Trường thừa phải bị bỏ qua: hệ thống tự cấp mã mới và không ghi đè booking A.

Tags: STT-11, S2, A2, P2

   |trường hợp          |trường   |giá trị    |
   |--------------------|---------|-----------|
   |gửi mã của booking A|bookingid|{booking A}|
   |gửi trường lạ       |foo      |"bar"      |

Đặt phòng kèm trường thừa:

* tạo booking A ở phòng "tạm"
* đặt phòng "tạm" từ "ngày 18" đến "ngày 20" cho khách chuẩn thêm trường <trường> là <giá trị>
* kiểm tra mã booking mới khác booking "A"
* kiểm tra đặt thành công phòng "tạm" từ "ngày 18" đến "ngày 20" cho khách chuẩn

Booking A không bị ghi đè:

* đọc booking "A"
* kiểm tra đọc đúng booking "A" của phòng "tạm" từ "ngày 10" đến "ngày 15" cho khách chuẩn
* kiểm tra phòng "tạm" có đúng "2" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
