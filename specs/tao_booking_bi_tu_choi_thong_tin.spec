# Tạo booking bị từ chối do thông tin khách

Kiểm tra hệ thống không nhận họ tên, điện thoại, email hoặc đặt cọc sai. Mỗi dòng chỉ sai một điểm.

- Phòng `${:SC_roomId}` là phòng tạm, tự tạo trước và tự xóa sau mỗi scenario.
- `ngày 10` là hôm nay cộng 10 ngày và 1 năm, để không trùng lịch người khác.

Tags: api, booking, fail, R3

* đăng nhập admin và lưu token vào biến ":SC_token"
* tạo phòng tạm và lưu roomid vào biến ":SC_roomId"

## 21. Khi thiếu firstname hoặc lastname

Họ và tên là bắt buộc, chỉ gõ dấu cách cũng coi như thiếu.

Tags: STT-21, S2, A2, P2

   |truong   |giaTri      |lyDo                         |
   |---------|------------|-----------------------------|
   |firstname|__SKIP__    |Firstname should not be blank|
   |firstname|__NULL__    |Firstname should not be blank|
   |firstname|            |Firstname should not be blank|
   |firstname|{3 dấu cách}|Firstname should not be blank|
   |lastname |__SKIP__    |Lastname should not be blank |
   |lastname |__NULL__    |Lastname should not be blank |
   |lastname |            |Lastname should not be blank |
   |lastname |{3 dấu cách}|Lastname should not be blank |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng <truong> là <giaTri>
* kiểm tra bị từ chối 400 có lý do <lyDo> và phòng "${:SC_roomId}" vẫn có "0" booking

## 22. Khi firstname ngoài 3–18 ký tự

Tên ngắn hơn 3 hoặc dài hơn 18 ký tự bị từ chối.

Tags: STT-22, S3, A2, P3

   |firstname          |
   |-------------------|
   |Ma                 |
   |Maianhthuyquynhchia|

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "firstname" là <firstname>
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "${:SC_roomId}" vẫn có "0" booking

## 23. Khi lastname ngoài 3–30 ký tự

Họ ngắn hơn 3 hoặc dài hơn 30 ký tự bị từ chối.

Tags: STT-23, S3, A2, P3

   |lastname                       |
   |-------------------------------|
   |Le                             |
   |Nguyenhoangtranlephamvudangbuii|

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "lastname" là <lastname>
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 30" và phòng "${:SC_roomId}" vẫn có "0" booking

## 24. Khi phone ngoài 11–21 ký tự hoặc rỗng

Dòng null không kiểm lý do vì hệ thống báo lỗi ngay khi đọc dữ liệu, không kèm danh sách lỗi.

Tags: STT-24, S3, A2, P3

   |phone                 |lyDo                          |
   |----------------------|------------------------------|
   |8490000000            |size must be between 11 and 21|
   |8490000000200000000022|size must be between 11 and 21|
   |                      |size must be between 11 and 21|
   |__NULL__              |__SKIP__                      |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "phone" là <phone>
* kiểm tra bị từ chối 400 có lý do <lyDo> và phòng "${:SC_roomId}" vẫn có "0" booking

## 25. Khi không gửi phone

Điện thoại là bắt buộc.

Tags: STT-25, S2, A2, P2, loi-he-thong

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "phone" là "__SKIP__"
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "${:SC_roomId}" vẫn có "0" booking

## 26. Khi email rỗng hoặc null

Dòng null không kiểm lý do vì hệ thống báo lỗi ngay khi đọc dữ liệu, không kèm danh sách lỗi.

Tags: STT-26, S2, A2, P2

   |email   |lyDo             |
   |--------|-----------------|
   |        |must not be empty|
   |__NULL__|__SKIP__         |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có lý do <lyDo> và phòng "${:SC_roomId}" vẫn có "0" booking

## 27. Khi không gửi email

Email là bắt buộc.

Tags: STT-27, S2, A2, P2, loi-he-thong

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là "__SKIP__"
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "${:SC_roomId}" vẫn có "0" booking

## 28. Khi email sai cấu trúc

Email thiếu @, thừa @, thiếu phần trước hoặc sau @, có dấu cách, hoặc dấu chấm sai chỗ.

Tags: STT-28, S3, A2, P3

   |email             |
   |------------------|
   |abc.com           |
   |a@@b.com          |
   |a@b@c.com         |
   |@example.com      |
   |huy@              |
   |h uy@example.com  |
   |huy n@example.com |
   |.huy@example.com  |
   |huy..n@example.com|

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 với lỗi "must be a well-formed email address" và phòng "${:SC_roomId}" vẫn có "0" booking

## 29. Khi một phần của email quá dài

Phần trước @ tối đa 64 ký tự, mỗi nhãn tên miền tối đa 63 ký tự.

Tags: STT-29, S3, A2, P3

   |email                 |
   |----------------------|
   |{65 chữ a}@example.com|
   |a@{64 chữ b}.com      |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 với lỗi "must be a well-formed email address" và phòng "${:SC_roomId}" vẫn có "0" booking

## 30. Khi email có dấu tiếng Việt hoặc tên miền thiếu đuôi

Hai dạng email này không dùng được để liên lạc nên phải bị từ chối.

Tags: STT-30, S3, A2, P3, loi-he-thong

   |email          |
   |---------------|
   |huỳ@example.com|
   |huy@example    |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "${:SC_roomId}" vẫn có "0" booking

## 31. Khi cả địa chỉ email dài hơn 254 ký tự

Dài 255 và 256 ký tự, vượt giới hạn 254.

Tags: STT-31, S3, A2, P3, loi-he-thong

   |doDai|email                                          |
   |-----|-----------------------------------------------|
   |255  |{64 chữ a}@{63 chữ b}.{63 chữ c}.{58 chữ d}.com|
   |256  |{64 chữ a}@{63 chữ b}.{63 chữ c}.{59 chữ d}.com|

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "email" là <email>
* kiểm tra bị từ chối 400 có nêu trường sai và phòng "${:SC_roomId}" vẫn có "0" booking

## 32. Khi nhiều trường sai cùng lúc

Tên rỗng và điện thoại quá ngắn: phải báo đủ cả hai lỗi trong một lần.

Tags: STT-32, S3, A2, P3

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách "Trần Thị" "" có email "mai.tran@example.com" và phone "123"
* kiểm tra bị từ chối 400 với lỗi "Firstname should not be blank" và lỗi "size must be between 11 and 21" và phòng "${:SC_roomId}" vẫn có "0" booking

## 33. Khi bị từ chối thì không lộ chi tiết nội bộ

Thông báo phải nêu lỗi cần sửa, nhưng không được để lộ tên class trong mã nguồn hay SQL.

Tags: STT-33, S3, A2, P3, loi-he-thong

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn nhưng "firstname" là "ab"
* kiểm tra thông báo lỗi không lộ tên class hay SQL
* kiểm tra bị từ chối 400 với lỗi "size must be between 3 and 18" và phòng "${:SC_roomId}" vẫn có "0" booking

## 63. Khi không gửi depositpaid hoặc gửi null

Phải nói rõ khách có đặt cọc hay không.

Tags: STT-63, S3, A2, P3, loi-he-thong

   |depositpaid|
   |-----------|
   |__SKIP__   |
   |__NULL__   |

* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn có đặt cọc <depositpaid>
* kiểm tra lỗi "400" và phòng "${:SC_roomId}" vẫn có "0" booking

___
* dọn mọi booking do scenario tạo
* dọn mọi phòng do scenario tạo
