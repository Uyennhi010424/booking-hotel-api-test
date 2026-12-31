# Tạo booking bị từ chối do thông tin khách

Kiểm tra hệ thống không nhận họ tên, điện thoại, email hoặc đặt cọc sai. Mỗi dòng chỉ sai một điểm.

- Phòng `"tạm"` là phòng do test tự tạo trước và tự xóa sau mỗi scenario.
- `"ngày 10"` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác. Các ngày khác tính tương tự.
- Khách chuẩn là khách Trần Thị Mai, thông tin hợp lệ, không đặt cọc.
- Tên trường gửi lên API: `firstname` là tên, `lastname` là họ, `phone` là điện thoại, `depositpaid` là đặt cọc.
- `không gửi` là bỏ hẳn trường đó, `gửi null` là gửi giá trị null, `để trống` là gửi chuỗi rỗng.
- `không kiểm` ở cột lý do nghĩa là chỉ kiểm status và số booking.
- `{64 chữ a}` nghĩa là chữ a lặp lại 64 lần.

Tags: api, booking, fail, R3

* đăng nhập admin
* tạo phòng tạm

## 21. Khi thiếu firstname hoặc lastname

Họ và tên là bắt buộc, chỉ gõ dấu cách cũng coi như thiếu.

Tags: STT-21, S2, A2, P2

   |trường   |giá trị     |lý do                        |
   |---------|------------|-----------------------------|
   |firstname|không gửi   |Firstname should not be blank|
   |firstname|gửi null    |Firstname should not be blank|
   |firstname|để trống    |Firstname should not be blank|
   |firstname|{3 dấu cách}|Firstname should not be blank|
   |lastname |không gửi   |Lastname should not be blank |
   |lastname |gửi null    |Lastname should not be blank |
   |lastname |để trống    |Lastname should not be blank |
   |lastname |{3 dấu cách}|Lastname should not be blank |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng <trường> là <giá trị>
* kiểm tra bị từ chối 400 có lý do <lý do> và phòng "tạm" vẫn có "0" booking

## 22. Khi firstname ngoài 3–18 ký tự

Tên ngắn hơn 3 hoặc dài hơn 18 ký tự bị từ chối.

Tags: STT-22, S3, A2, P3

   |trường hợp|tên                |
   |----------|-------------------|
   |2 ký tự   |Ma                 |
   |19 ký tự  |Maianhthuyquynhchia|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "firstname" là <tên>
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "tạm" vẫn có "0" booking

## 23. Khi lastname ngoài 3–30 ký tự

Họ ngắn hơn 3 hoặc dài hơn 30 ký tự bị từ chối.

Tags: STT-23, S3, A2, P3

   |trường hợp|họ                             |
   |----------|-------------------------------|
   |2 ký tự   |Le                             |
   |31 ký tự  |Nguyenhoangtranlephamvudangbuii|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "lastname" là <họ>
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 30" và phòng "tạm" vẫn có "0" booking

## 24. Khi phone ngoài 11–21 ký tự hoặc rỗng

Dòng null không kiểm lý do vì hệ thống báo lỗi ngay khi đọc dữ liệu, không kèm danh sách lỗi.

Tags: STT-24, S3, A2, P3

   |trường hợp|điện thoại            |lý do                         |
   |----------|----------------------|------------------------------|
   |10 ký tự  |8490000000            |size must be between 11 and 21|
   |22 ký tự  |8490000000200000000022|size must be between 11 and 21|
   |để trống  |để trống              |size must be between 11 and 21|
   |gửi null  |gửi null              |không kiểm                    |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "phone" là <điện thoại>
* kiểm tra bị từ chối 400 có lý do <lý do> và phòng "tạm" vẫn có "0" booking

## 25. Khi không gửi phone

Điện thoại là bắt buộc.

Tags: STT-25, S2, A2, P2, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng không gửi "phone"
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "tạm" vẫn có "0" booking

## 26. Khi email rỗng hoặc null

Dòng null không kiểm lý do vì hệ thống báo lỗi ngay khi đọc dữ liệu, không kèm danh sách lỗi.

Tags: STT-26, S2, A2, P2

   |email   |lý do            |
   |--------|-----------------|
   |để trống|must not be empty|
   |gửi null|không kiểm       |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có lý do <lý do> và phòng "tạm" vẫn có "0" booking

## 27. Khi không gửi email

Email là bắt buộc.

Tags: STT-27, S2, A2, P2, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng không gửi "email"
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "tạm" vẫn có "0" booking

## 28. Khi email sai cấu trúc

Email thiếu @, thừa @, thiếu phần trước hoặc sau @, có dấu cách, hoặc dấu chấm sai chỗ.

Tags: STT-28, S3, A2, P3

   |trường hợp              |email             |
   |------------------------|------------------|
   |thiếu @                 |abc.com           |
   |hai @ liền nhau         |a@@b.com          |
   |hai @ tách rời          |a@b@c.com         |
   |thiếu phần trước @      |@example.com      |
   |thiếu phần sau @        |huy@              |
   |dấu cách sau chữ đầu    |h uy@example.com  |
   |dấu cách trước chữ cuối |huy n@example.com |
   |bắt đầu bằng dấu chấm   |.huy@example.com  |
   |hai dấu chấm liền nhau  |huy..n@example.com|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 với lỗi "must be a well-formed email address" và phòng "tạm" vẫn có "0" booking

## 29. Khi một phần của email quá dài

Phần trước @ tối đa 64 ký tự, mỗi nhãn tên miền tối đa 63 ký tự.

Tags: STT-29, S3, A2, P3

   |trường hợp          |email                 |
   |--------------------|----------------------|
   |phần trước @ dài 65 |{65 chữ a}@example.com|
   |nhãn tên miền dài 64|a@{64 chữ b}.com      |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 với lỗi "must be a well-formed email address" và phòng "tạm" vẫn có "0" booking

## 30. Khi email có dấu tiếng Việt hoặc tên miền thiếu đuôi

Hai dạng email này không dùng được để liên lạc nên phải bị từ chối.

Tags: STT-30, S3, A2, P3, loi-he-thong

   |trường hợp         |email          |
   |-------------------|---------------|
   |có dấu tiếng Việt  |huỳ@example.com|
   |tên miền thiếu đuôi|huy@example    |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "tạm" vẫn có "0" booking

## 31. Khi cả địa chỉ email dài hơn 254 ký tự

Dài 255 và 256 ký tự, vượt giới hạn 254.

Tags: STT-31, S3, A2, P3, loi-he-thong

   |trường hợp   |email                                          |
   |-------------|-----------------------------------------------|
   |dài 255 ký tự|{64 chữ a}@{63 chữ b}.{63 chữ c}.{58 chữ d}.com|
   |dài 256 ký tự|{64 chữ a}@{63 chữ b}.{63 chữ c}.{59 chữ d}.com|

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "tạm" vẫn có "0" booking

## 32. Khi nhiều trường sai cùng lúc

Tên rỗng và điện thoại quá ngắn: phải báo đủ cả hai lỗi trong một lần.

Tags: STT-32, S3, A2, P3

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "firstname" là "để trống" và "phone" là "123"
* kiểm tra bị từ chối 400 với lỗi "Firstname should not be blank" và lỗi "size must be between 11 and 21" và phòng "tạm" vẫn có "0" booking

## 33. Khi bị từ chối thì không lộ chi tiết nội bộ

Thông báo phải nêu lỗi cần sửa, nhưng không được để lộ tên class trong mã nguồn hay SQL.

Tags: STT-33, S3, A2, P3, loi-he-thong

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "firstname" là "ab"
* kiểm tra thông báo lỗi không lộ tên class hay SQL
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "tạm" vẫn có "0" booking

## 63. Khi không gửi depositpaid hoặc gửi null

Phải nói rõ khách có đặt cọc hay không.

Tags: STT-63, S3, A2, P3, loi-he-thong

   |đặt cọc  |
   |---------|
   |không gửi|
   |gửi null |

* đặt phòng "tạm" từ "ngày 10" đến "ngày 12" cho khách chuẩn với đặt cọc <đặt cọc>
* kiểm tra lỗi "400" và phòng "tạm" vẫn có "0" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
