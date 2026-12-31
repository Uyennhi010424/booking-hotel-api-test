# Kết quả test API: Tạo Booking Hotel

| Thông tin          | Nội dung                                                                |
| ------------------ | ----------------------------------------------------------------------- |
| Người thực hiện    | Lê Uyển Nhi                                                             |
| Ngày chạy          | 31/12/2026, 10:22 đến 10:29                                             |
| Hệ thống           | https://automationintesting.online                                      |
| Công cụ            | Gauge, Java, Maven                                                      |
| Tài liệu liên quan | Test Scenario: Tạo Booking Hotel (65 scenario, 134 STT trong file Word) |

## 1. Kết quả theo API

| Nội dung                             | API                            |   Tổng |   Pass |   Fail | Chưa chạy |
| ------------------------------------ | ------------------------------ | -----: | -----: | -----: | --------: |
| 01. API Tra cứu phòng                | `GET /api/room/{id}`           |      4 |      3 |  **1** |         0 |
| 02. API Tra cứu lịch đặt của phòng   | `GET /api/booking/summary`     |      5 |      3 |  **2** |         0 |
| 03. API Tra cứu phòng không khả dụng | `GET /api/booking/unavailable` |      5 |      2 |  **3** |         0 |
| 04. API Tạo booking                  | `POST /api/booking`            |     38 |     25 | **13** |         0 |
| 05. API Đọc booking theo mã          | `GET /api/booking/{id}`        |      3 |      3 |      0 |         0 |
| 06. API Danh sách booking theo phòng | `GET /api/booking?roomid=`     |      4 |      3 |  **1** |         0 |
| 07. Tích hợp: Đặt phòng thành công   | summary → POST → summary       |      2 |      2 |      0 |         0 |
| 08. Tích hợp: Đặt phòng thất bại     | summary → POST → summary       |      1 |      1 |      0 |         0 |
| 09. Tích hợp: Xóa rồi đặt lại        | DELETE → summary → POST        |      1 |      1 |      0 |         0 |
| 10. Kiểm tra chung cho nhiều API     | Sai method, token sai          |      2 |      2 |      0 |         0 |
| **Tổng**                             |                                | **65** | **45** | **20** |     **0** |

- Bảng đếm theo scenario. Một scenario có thể thử nhiều dữ liệu, chỉ cần một dữ liệu sai là cả scenario tính Fail. Tổng cộng 156 lượt: 128 đạt, 28 không đạt.
- Cả 20 scenario Fail đều do web làm sai, không phải do script.
- Tính theo file Word: 105 Pass, 25 Fail, 4 Chưa chạy trên 134 STT (xem phần 5).

## 2. Kết luận và đề xuất

**Kết luận: chưa nên cho phát hành tính năng Tạo Booking.** Còn 7 lỗi phải sửa trước: scenario 47, 59, 13, 39, 31, 49, 14.

### Phải sửa trước khi phát hành

| Scenario | Web đang làm gì                                                                                                                           | Đề xuất                                                                                                           |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 47       | Tra lịch với roomid là "1 OR 1=1" thì web trả 200 và lộ lịch của mọi phòng, không cần đăng nhập                                           | roomid không phải số nguyên dương thì trả 400. Truyền roomid vào câu SQL bằng tham số, không ghép chuỗi           |
| 59       | Lấy danh sách booking với roomid là "1 OR 1=1" thì web trả 200, lộ booking và tên khách của nhiều phòng (đã đăng nhập admin)              | Sửa giống scenario 47, ở API GET /api/booking                                                                     |
| 13       | Phòng đã có booking A từ ngày 10 đến 15. Gửi yêu cầu cùng ngày, kèm bookingid của A thì vẫn đặt được (201), phòng có 2 booking trùng ngày | Bỏ qua bookingid khi tạo booking. Trùng lịch thì luôn trả 409                                                     |
| 39       | Gửi Accept là application/xml thì web báo 406 nhưng booking vẫn được lưu                                                                  | Kiểm tra Accept trước khi lưu. Đã trả 406 thì không lưu booking                                                   |
| 31       | Email 255 ký tự vẫn đặt được (201). Email 256 ký tự thì web báo 500 nhưng booking vẫn được lưu                                            | Email dài hơn 254 ký tự thì trả 400 trước khi lưu. Gặp lỗi 500 thì phải hủy booking vừa lưu                       |
| 49       | Phòng có booking từ ngày 10 đến 15. Tra phòng bận từ ngày 11 đến 13, 8 đến 12 hoặc 13 đến 18 đều không thấy phòng này                     | Tính phòng là bận khi ngày nhận của booking trước ngày trả cần tra, và ngày trả của booking sau ngày nhận cần tra |
| 14       | Đặt phòng số 999999 không tồn tại vẫn được (201)                                                                                          | Kiểm tra phòng trước khi lưu. Không có phòng thì trả 404 và không lưu booking                                     |

### Cần người phụ trách nghiệp vụ chốt

| Scenario | Web đang làm gì                                                                                             | Đề xuất                                                                                                    |
| -------- | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| 5        | Khách A nhận phòng ngày 10. Khách mới ở từ ngày 8 và trả phòng đúng ngày 10 thì bị từ chối (409)            | Chốt: có cho hai khách trả và nhận phòng trong cùng một ngày không? Nếu có, trường hợp này phải trả 201    |
| 25       | Không gửi phone vẫn đặt được (201), trong khi gửi phone rỗng thì bị từ chối (400)                           | Chốt: phone có bắt buộc không? Nếu có, thiếu phone thì trả 400 và nêu tên trường phone                     |
| 27       | Không gửi email vẫn đặt được (201), trong khi gửi email rỗng thì bị từ chối (400)                           | Chốt: email có bắt buộc không? Nếu có, thiếu email thì trả 400 và nêu tên trường email                     |
| 63       | Không gửi depositpaid vẫn đặt được (201) và bị lưu là chưa đặt cọc, trong khi gửi null thì bị từ chối (400) | Chốt: depositpaid có bắt buộc không? Nếu có, thiếu thì trả 400. Nếu không, ghi rõ mặc định là chưa đặt cọc |

### Có thể sửa sau

| Scenario | Web đang làm gì                                                                                                          | Đề xuất                                                                      |
| -------- | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| 16       | Đặt trùng lịch bị từ chối (409) nhưng web không kèm nội dung nào                                                         | Trả 409 kèm trường error, ví dụ "Phòng đã có người đặt trong những ngày này" |
| 18       | Không gửi phần bookingdates thì web báo 500                                                                              | Trả 400 và nêu thiếu bookingdates                                            |
| 30       | Email "huỳ@example.com" và "huy@example" vẫn đặt được (201)                                                              | Trả 400 khi email có chữ có dấu, hoặc tên miền không có đuôi như .com        |
| 33       | Gửi firstname "ab" thì bị từ chối đúng (400), nhưng thông báo lộ com.automationintesting và SQLException                 | Chỉ trả tên trường sai và lý do, bỏ tên class và SQL                         |
| 38       | Gửi roomid là số lẻ thì web tự bỏ phần lẻ, gửi firstname là số 12345 thì web tự đổi thành chữ. Cả hai đều đặt được (201) | Trả 400 khi roomid không phải số nguyên hoặc firstname không phải chữ        |
| 41       | Tra phòng số 999999 và số 0 thì web báo 500                                                                              | Trả 404, báo không tìm thấy phòng                                            |
| 46       | Tra lịch với roomid là "abc" thì web báo 500                                                                             | Trả 400, báo roomid phải là số                                               |
| 51       | Tra phòng bận với ngày nhận hoặc ngày trả là "abc" thì web báo 500                                                       | Trả 400, báo ngày phải theo dạng năm-tháng-ngày                              |
| 52       | Tra phòng bận với ngày trả bằng hoặc trước ngày nhận thì web vẫn trả 200, danh sách trống                                | Trả 400, báo ngày trả phải sau ngày nhận                                     |

Lỗi 59 ở mức P3 nhưng vẫn phải sửa trước, vì cùng kiểu với lỗi P0 số 47 và lộ cả tên khách.

### Điều kiện để phát hành

1. Scenario 47, 59, 13, 39, 31, 49, 14 đều Pass.
2. Có câu trả lời cho scenario 5, 25, 27, 63, và web làm đúng theo câu trả lời đó.
3. Chạy lại đủ 65 scenario, không có Fail nào ngoài nhóm "Có thể sửa sau".

Đây là đề xuất của QC. Trưởng nhóm hoặc người phụ trách sản phẩm quyết định cuối cùng.

## 3. Các lỗi tìm được

P0 là nặng nhất, P3 là nhẹ nhất. Minh chứng của từng lỗi nằm ở phần 6.

| Mức | STT | Lỗi                                                            | Mong đợi                                               | Thực tế                                                                                       |
| --- | --: | -------------------------------------------------------------- | ------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| P0  |  47 | SQL injection ở API lịch, không cần đăng nhập                  | Từ chối (400); không lộ lịch phòng khác                | Vẫn trả về (200); lộ lịch của mọi phòng                                                       |
| P1  |  13 | Gửi kèm bookingid của booking A thì đặt đè được lên lịch của A | Từ chối (409); phòng vẫn có 1 booking                  | Vẫn đặt được (201); phòng có 2 booking cùng ngày                                              |
| P2  |   5 | Ngày trả bằng ngày nhận của booking A vẫn bị coi là trùng      | Đặt được, vì khách mới trả phòng đúng ngày khách A đến | Bị từ chối (409)                                                                              |
| P2  |  14 | Đặt được phòng không tồn tại                                   | Từ chối (4xx); không tạo booking                       | Vẫn đặt được (201) ở phòng 999999                                                             |
| P2  |  18 | Thiếu phần ngày ở thì lỗi máy chủ                              | Từ chối (400)                                          | Lỗi máy chủ (500)                                                                             |
| P2  |  25 | Không gửi điện thoại vẫn đặt được                              | Từ chối (400); nêu rõ trường sai                       | Vẫn đặt được (201)                                                                            |
| P2  |  27 | Không gửi email vẫn đặt được                                   | Từ chối (400); nêu rõ trường sai                       | Vẫn đặt được (201)                                                                            |
| P2  |  39 | Báo 406 nhưng vẫn lưu booking                                  | Từ chối (406); không lưu booking                       | Báo từ chối (406) nhưng vẫn lưu booking                                                       |
| P2  |  49 | Tra phòng bận bỏ sót phòng chỉ bận một phần                    | Phòng nằm trong danh sách bận                          | Phòng không có trong danh sách bận                                                            |
| P3  |  16 | Từ chối do trùng lịch nhưng không có thông báo                 | Từ chối (409); có kèm thông báo                        | Từ chối (409) nhưng không có thông báo                                                        |
| P3  |  30 | Email có dấu tiếng Việt hoặc tên miền thiếu đuôi vẫn được nhận | Từ chối (400); nêu rõ trường sai                       | Vẫn đặt được (201), cả 2 trường hợp                                                           |
| P3  |  31 | Email dài hơn 254 ký tự vẫn được lưu                           | Từ chối (400); không lưu booking                       | Email 255 ký tự: vẫn đặt được (201). Email 256 ký tự: lỗi máy chủ (500) nhưng vẫn lưu booking |
| P3  |  33 | Thông báo lỗi lộ tên class và SQL trong mã nguồn               | Từ chối (400); không lộ tên class hay SQL              | Từ chối (400) nhưng lộ tên class và SQL                                                       |
| P3  |  38 | Kiểu dữ liệu gần đúng bị tự đổi                                | Từ chối (400)                                          | Vẫn đặt được (201), cả 2 trường hợp                                                           |
| P3  |  41 | Tra phòng không tồn tại thì lỗi máy chủ                        | Báo không tìm thấy (404)                               | Lỗi máy chủ (500)                                                                             |
| P3  |  46 | Số phòng là chữ thì lỗi máy chủ                                | Từ chối (400)                                          | roomid là chữ: lỗi máy chủ (500). Thiếu roomid: đạt (400)                                     |
| P3  |  51 | Ngày sai dạng thì lỗi máy chủ                                  | Từ chối (400)                                          | Ngày là chữ: lỗi máy chủ (500). Thiếu ngày: đạt (400)                                         |
| P3  |  52 | Khoảng ngày vô lý vẫn trả 200                                  | Từ chối (400)                                          | Vẫn trả về (200), danh sách trống                                                             |
| P3  |  59 | SQL injection ở danh sách booking (cần đăng nhập)              | Từ chối (400); không trả booking nào                   | Vẫn trả về (200); lộ booking của nhiều phòng                                                  |
| P3  |  63 | Không gửi depositpaid vẫn đặt được                             | Từ chối (400); không lưu booking                       | Không gửi: vẫn đặt được (201). Gửi null: đạt (400)                                            |

## 4. Bảng 1: Kết quả theo scenario

- **Đặt được** nghĩa là: web trả 201, thông tin trả về đúng như đã gửi và lịch phòng có thêm khoảng ngày đó.
- **Booking A** là booking đặt trước ở phòng tạm, từ ngày 10 đến ngày 15.
- **Phòng tạm** do test tự tạo rồi tự xóa.
- **Khớp dự kiến** là kết quả thật có giống cột "Dự kiến" trong đề không.

### Spec 1: Tạo booking thành công

File: [tao_booking_thanh_cong.spec](specs/tao_booking_thanh_cong.spec)

**Kết quả:** ✅ 10 Pass, ❌ 1 Fail (scenario 5)

| STT | Scenario                                    | Mong đợi                                               | Thực tế                                                             | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------- | ------------------------------------------------------ | ------------------------------------------------------------------- | ------- | ------------ |
|   1 | Phòng còn trống và thông tin hợp lệ         | Đặt được, dù có hay không đặt cọc                      | Cả 2 trường hợp 201, đúng như đã gửi                                | ✅ Pass | Có           |
|   2 | Phòng chưa có booking nào                   | Đặt được; lịch phòng tăng từ 0 lên 1 booking           | 201; lịch từ 0 lên 1 booking                                        | ✅ Pass | Có           |
|   3 | Lưu trú 1 đêm rồi đặt tiếp từ đúng ngày trả | Cả hai lần đều đặt được                                | Cả hai 201; phòng có 2 booking                                      | ✅ Pass | Có           |
|   4 | Khoảng mới không trùng booking A            | Đặt được; phòng có 2 booking                           | Cả 3 trường hợp 201; phòng có 2 booking                             | ✅ Pass | Có           |
|   5 | Ngày trả bằng ngày nhận của booking A       | Đặt được, vì khách mới trả phòng đúng ngày khách A đến | Bị từ chối (409)                                                    | ❌ Fail | Có           |
|   6 | Cùng ngày với A nhưng khác phòng            | Đặt được ở phòng thứ hai; phòng thứ nhất không đổi     | Phòng thứ hai trả 201; phòng tạm vẫn 1 booking, không lẫn danh sách | ✅ Pass | Có           |
|   7 | Thông tin khách ở đúng giá trị biên         | Đặt được                                               | Cả 6 trường hợp 201                                                 | ✅ Pass | Có           |
|   8 | Họ tên có dấu, dấu nháy, gạch nối           | Đặt được; tên lưu đúng từng ký tự                      | Cả 3 trường hợp 201; tên lưu đúng từng ký tự                        | ✅ Pass | Có           |
|   9 | Họ tên chứa chuỗi kiểu tấn công             | Đặt được; tên lưu như chữ bình thường                  | Cả 2 trường hợp 201; lưu nguyên văn; lịch vẫn 200                   | ✅ Pass | Có           |
|  10 | Email hợp lệ theo nhiều dạng                | Đặt được                                               | Cả 6 trường hợp 201                                                 | ✅ Pass | Có           |
|  11 | Gửi thêm bookingid hoặc field lạ            | Đặt được với mã mới; booking A không đổi               | Cả 2 trường hợp 201; mã mới; A không đổi                            | ✅ Pass | Có           |

### Spec 2: Bị từ chối do phòng không khả dụng

File: [tao_booking_bi_tu_choi_phong.spec](specs/tao_booking_bi_tu_choi_phong.spec)

**Kết quả:** ✅ 2 Pass, ❌ 3 Fail (scenario 13, 14, 16)

| STT | Scenario                                       | Mong đợi                                         | Thực tế                                          | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------------- | ------------------------------------------------ | ------------------------------------------------ | ------- | ------------ |
|  12 | Khoảng mới giao với booking A                  | Từ chối (409); phòng vẫn có 1 booking            | Cả 10 trường hợp 409; phòng vẫn 1 booking        | ✅ Pass | Có           |
|  13 | Gửi kèm bookingid của chính booking đang trùng | Từ chối (409); phòng vẫn có 1 booking            | Vẫn đặt được (201); phòng có 2 booking cùng ngày | ❌ Fail | Có           |
|  14 | roomid không tồn tại                           | Từ chối (4xx); không tạo booking                 | Vẫn đặt được (201) ở phòng 999999                | ❌ Fail | Có           |
|  15 | Thiếu roomid hoặc roomid không dương           | Từ chối (400); nêu rõ số phòng phải từ 1 trở lên | Cả 3 trường hợp 400, đúng lý do                  | ✅ Pass | Có           |
|  16 | Bị từ chối do trùng lịch thì có thông báo      | Từ chối (409); có kèm thông báo                  | Từ chối (409) nhưng không có thông báo           | ❌ Fail | Có           |

### Spec 3: Bị từ chối do thời gian lưu trú

File: [tao_booking_bi_tu_choi_ngay.spec](specs/tao_booking_bi_tu_choi_ngay.spec)

**Kết quả:** ✅ 3 Pass, ❌ 1 Fail (scenario 18)

| STT | Scenario                              | Mong đợi                            | Thực tế                                   | Kết quả | Khớp dự kiến |
| --: | ------------------------------------- | ----------------------------------- | ----------------------------------------- | ------- | ------------ |
|  17 | Thiếu ngày nhận hoặc ngày trả         | Từ chối (400); nêu rõ ngày bị thiếu | Cả 6 trường hợp 400, must not be null     | ✅ Pass | Có           |
|  18 | Thiếu cả object bookingdates          | Từ chối (400)                       | Lỗi máy chủ (500)                         | ❌ Fail | Có           |
|  19 | Ngày trả không sau ngày nhận          | Từ chối (400 hoặc 409)              | Cả 2 trường hợp 409                       | ✅ Pass | Có           |
|  20 | Ngày sai định dạng hoặc không tồn tại | Từ chối (400)                       | Cả 4 trường hợp 400, không có fieldErrors | ✅ Pass | Có           |

### Spec 4: Bị từ chối do thông tin khách

File: [tao_booking_bi_tu_choi_thong_tin.spec](specs/tao_booking_bi_tu_choi_thong_tin.spec)

**Kết quả:** ✅ 8 Pass, ❌ 6 Fail (scenario 25, 27, 30, 31, 33, 63)

| STT | Scenario                                         | Mong đợi                                         | Thực tế                                                                                       | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------------ | ------------------------------------------------ | --------------------------------------------------------------------------------------------- | ------- | ------------ |
|  21 | Thiếu firstname hoặc lastname                    | Từ chối (400); nêu rõ họ hoặc tên bị thiếu       | Cả 8 trường hợp 400, đúng lý do                                                               | ✅ Pass | Có           |
|  22 | firstname ngoài 3–18 ký tự                       | Từ chối (400); nêu rõ tên phải từ 3 đến 18 ký tự | Cả 2 trường hợp 400, đúng lý do                                                               | ✅ Pass | Có           |
|  23 | lastname ngoài 3–30 ký tự                        | Từ chối (400); nêu rõ họ phải từ 3 đến 30 ký tự  | Cả 2 trường hợp 400, đúng lý do                                                               | ✅ Pass | Có           |
|  24 | phone ngoài 11–21 ký tự hoặc rỗng                | Từ chối (400)                                    | Cả 4 trường hợp 400; trường hợp null không có fieldErrors                                     | ✅ Pass | Có           |
|  25 | Không gửi phone                                  | Từ chối (400); nêu rõ trường sai                 | Vẫn đặt được (201)                                                                            | ❌ Fail | Có           |
|  26 | Email rỗng hoặc null                             | Từ chối (400)                                    | Cả 2 trường hợp 400; trường hợp null không có fieldErrors                                     | ✅ Pass | Có           |
|  27 | Không gửi email                                  | Từ chối (400); nêu rõ trường sai                 | Vẫn đặt được (201)                                                                            | ❌ Fail | Có           |
|  28 | Email sai cấu trúc                               | Từ chối (400); nêu rõ email sai dạng             | Cả 9 trường hợp 400, đúng lý do                                                               | ✅ Pass | Có           |
|  29 | Một phần của email quá dài                       | Từ chối (400); nêu rõ email sai dạng             | Cả 2 trường hợp 400, đúng lý do                                                               | ✅ Pass | Có           |
|  30 | Email có dấu tiếng Việt hoặc tên miền thiếu đuôi | Từ chối (400); nêu rõ trường sai                 | Vẫn đặt được (201), cả 2 trường hợp                                                           | ❌ Fail | Có           |
|  31 | Cả địa chỉ email dài hơn 254 ký tự               | Từ chối (400); không lưu booking                 | Email 255 ký tự: vẫn đặt được (201). Email 256 ký tự: lỗi máy chủ (500) nhưng vẫn lưu booking | ❌ Fail | Có           |
|  32 | Nhiều trường sai cùng lúc                        | Từ chối (400); nêu đủ cả hai lỗi                 | 400; có lỗi của cả hai trường                                                                 | ✅ Pass | Có           |
|  33 | Bị từ chối thì không lộ chi tiết nội bộ          | Từ chối (400); không lộ tên class hay SQL        | Từ chối (400) nhưng lộ tên class và SQL                                                       | ❌ Fail | Có           |
|  63 | Không gửi depositpaid hoặc gửi null              | Từ chối (400); không lưu booking                 | Không gửi: vẫn đặt được (201). Gửi null: đạt (400)                                            | ❌ Fail | Có           |

### Spec 5: Bị từ chối do request sai

File: [tao_booking_bi_tu_choi_request.spec](specs/tao_booking_bi_tu_choi_request.spec)

**Kết quả:** ✅ 5 Pass, ❌ 2 Fail (scenario 38, 39)

| STT | Scenario                               | Mong đợi                         | Thực tế                                 | Kết quả | Khớp dự kiến |
| --: | -------------------------------------- | -------------------------------- | --------------------------------------- | ------- | ------------ |
|  34 | Dùng sai HTTP method                   | Từ chối (405); dữ liệu không đổi | Cả 6 API 405; booking A không đổi       | ✅ Pass | Có           |
|  35 | Content-Type thiếu hoặc sai            | Từ chối (415); không lưu booking | Cả 2 trường hợp 415; phòng 0 booking    | ✅ Pass | Có           |
|  36 | Body rỗng hoặc JSON sai cú pháp        | Từ chối (400)                    | Cả 2 trường hợp 400                     | ✅ Pass | Có           |
|  37 | Field sai kiểu dữ liệu                 | Từ chối (400)                    | Cả 3 trường hợp 400                     | ✅ Pass | Có           |
|  38 | Kiểu gần đúng bị ép ngầm               | Từ chối (400)                    | Vẫn đặt được (201), cả 2 trường hợp     | ❌ Fail | Có           |
|  39 | Client yêu cầu Accept: application/xml | Từ chối (406); không lưu booking | Báo từ chối (406) nhưng vẫn lưu booking | ❌ Fail | Có           |
|  65 | GET với Accept: application/xml        | Từ chối (406)                    | 406, body rỗng                          | ✅ Pass | Có           |

### Spec 6: Tra cứu phòng và lịch phòng

File: [tra_cuu_phong_va_lich.spec](specs/tra_cuu_phong_va_lich.spec)

**Kết quả:** ✅ 8 Pass, ❌ 6 Fail (scenario 41, 46, 47, 49, 51, 52)

| STT | Scenario                                       | Mong đợi                                           | Thực tế                                                   | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------------- | -------------------------------------------------- | --------------------------------------------------------- | ------- | ------------ |
|  40 | Tra phòng tồn tại                              | Trả đủ thông tin phòng (200)                       | Phòng 1, 2, 3 đều 200, đủ trường, đúng kiểu               | ✅ Pass | Có           |
|  41 | Tra phòng không tồn tại                        | Báo không tìm thấy (404)                           | Lỗi máy chủ (500)                                         | ❌ Fail | Có           |
|  42 | id phòng sai định dạng                         | Từ chối (4xx)                                      | Cả 3 trường hợp 404                                       | ✅ Pass | Có           |
|  43 | Xem lịch phòng chưa có booking                 | Trả lịch trống (200)                               | 200; lịch trống                                           | ✅ Pass | Có           |
|  44 | Xem lịch phòng có nhiều booking                | Trả đủ 2 khoảng ngày (200); không lộ tên khách     | 200; đủ 2 khoảng; không có tên khách                      | ✅ Pass | Có           |
|  45 | Xem lịch phòng không tồn tại                   | Báo không tìm thấy (404) hoặc trả lịch trống (200) | 200; lịch trống                                           | ✅ Pass | Có           |
|  46 | roomid của lịch bị thiếu hoặc là chữ           | Từ chối (400)                                      | roomid là chữ: lỗi máy chủ (500). Thiếu roomid: đạt (400) | ❌ Fail | Có           |
|  47 | roomid của lịch chứa mã SQL                    | Từ chối (400); không lộ lịch phòng khác            | Vẫn trả về (200); lộ lịch của mọi phòng                   | ❌ Fail | Có           |
|  48 | Khoảng tra bao trọn booking A                  | Phòng nằm trong danh sách bận, đúng một lần        | Cả 2 trường hợp 200; có phòng tạm đúng 1 lần              | ✅ Pass | Có           |
|  49 | Khoảng tra chỉ giao một phần booking A         | Phòng nằm trong danh sách bận                      | Phòng không có trong danh sách bận                        | ❌ Fail | Có           |
|  50 | Khoảng tra không chạm booking A                | Phòng không nằm trong danh sách bận                | Cả 4 trường hợp 200; không có phòng tạm                   | ✅ Pass | Có           |
|  51 | Tra phòng bận thiếu ngày hoặc ngày sai dạng    | Từ chối (400)                                      | Ngày là chữ: lỗi máy chủ (500). Thiếu ngày: đạt (400)     | ❌ Fail | Có           |
|  52 | Tra phòng bận với ngày trả không sau ngày nhận | Từ chối (400)                                      | Vẫn trả về (200), danh sách trống                         | ❌ Fail | Có           |
|  53 | Gửi token sai tới API công khai                | Kết quả giống như khi không gửi token              | Cả 4 API trả như khi không gửi token                      | ✅ Pass | Có           |

### Spec 7: Đọc lại booking và quyền truy cập

File: [doc_lai_booking.spec](specs/doc_lai_booking.spec)

**Kết quả:** ✅ 6 Pass, ❌ 1 Fail (scenario 59)

| STT | Scenario                                         | Mong đợi                                       | Thực tế                                           | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------------ | ---------------------------------------------- | ------------------------------------------------- | ------- | ------------ |
|  54 | Đọc booking theo id bằng token hợp lệ            | Trả đúng thông tin đã đặt (200)                | 200; khớp đã gửi; không có email, phone           | ✅ Pass | Có           |
|  55 | Đọc booking không có token hoặc token sai        | Từ chối (401 hoặc 403); không lộ dữ liệu khách | Cả 2 trường hợp 403, body rỗng                    | ✅ Pass | Có           |
|  56 | id booking không tồn tại hoặc là chữ             | Báo không tìm thấy (404)                       | Cả 2 trường hợp 404                               | ✅ Pass | Có           |
|  57 | Lấy danh sách theo phòng bằng token hợp lệ       | Trả đủ 2 booking của phòng (200)               | 200; đúng 2 booking, đều của phòng tạm, khớp lịch | ✅ Pass | Có           |
|  58 | Lấy danh sách không có token hoặc token sai      | Từ chối (401 hoặc 403); không lộ dữ liệu khách | Cả 4 cách gọi 403, body rỗng                      | ✅ Pass | Có           |
|  59 | roomid của danh sách chứa mã SQL                 | Từ chối (400); không trả booking nào           | Vẫn trả về (200); lộ booking của nhiều phòng      | ❌ Fail | Có           |
|  64 | Lấy danh sách không kèm roomid bằng token hợp lệ | Trả danh sách có booking A (200)               | 200; có booking A                                 | ✅ Pass | Có           |

### Spec 8: Trọn luồng và trạng thái booking

File: [luong_dat_phong.spec](specs/luong_dat_phong.spec)

**Kết quả:** ✅ 3 Pass, ❌ 0 Fail

| STT | Scenario                                 | Mong đợi                                      | Thực tế                                | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------- | --------------------------------------------- | -------------------------------------- | ------- | ------------ |
|  60 | Đặt phòng trọn luồng thành công          | Đặt được; thông tin khớp ở mọi API            | 201; khớp ở mọi API                    | ✅ Pass | Có           |
|  61 | Yêu cầu bị từ chối thì dữ liệu không đổi | Cả 3 yêu cầu bị từ chối; booking A giữ nguyên | 409, 409, 400; vẫn đúng 1 booking là A | ✅ Pass | Có           |
|  62 | Xóa booking thì đặt lại được             | Admin xóa được; sau đó đặt lại được           | 403, 202, lịch trống, 201              | ✅ Pass | Có           |

## 5. Bảng 2: Kết quả theo file Word

Đủ 134 STT, để chép vào cột "Kết quả" của file Word.

- Status ghi theo thứ tự các lần gọi. "Phòng bận" là API tra phòng bận, "đặt" là API đặt phòng.
- Không truy cập được database của web, nên phần "database" được kiểm thay bằng lịch phòng và danh sách booking (STT 60, 111, 117, 122, 123, 124).

**Kết quả:** ✅ 105 Pass, ❌ 25 Fail, ⚪ 4 Chưa chạy

- ❌ **Fail:** STT 4, 5, 12, 15, 17, 18, 21, 22, 23, 33, 36, 37, 38, 39, 40, 64, 78, 81, 98, 99, 102, 103, 109, 110, 111.
- ⚪ **Chưa chạy:** STT 19, 125, 126, 127.

| STT Word | Kết quả      | Status thực tế             | Ghi chú                                                                    |
| -------: | ------------ | -------------------------- | -------------------------------------------------------------------------- |
|        1 | ✅ Pass      | 200                        | Scenario 40                                                                |
|        2 | ✅ Pass      | 200                        | Scenario 40                                                                |
|        3 | ✅ Pass      | 200                        | Scenario 40                                                                |
|        4 | ❌ Fail      | 500                        | Scenario 41. Phải là 404                                                   |
|        5 | ❌ Fail      | 500                        | Scenario 41. Phải là 404                                                   |
|        6 | ✅ Pass      | 404                        | Scenario 42                                                                |
|        7 | ✅ Pass      | 404                        | Scenario 42                                                                |
|        8 | ✅ Pass      | 404                        | Scenario 42                                                                |
|        9 | ✅ Pass      | 200 (phòng bận), 201 (đặt) | Scenario 60                                                                |
|       10 | ✅ Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                             |
|       11 | ✅ Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                             |
|       12 | ❌ Fail      | 200 (phòng bận), 409 (đặt) | Scenario 50, 5. Tra phòng bận đúng; đặt phòng bị từ chối nhầm              |
|       13 | ✅ Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                             |
|       14 | ✅ Pass      | 200 (phòng bận), 409 (đặt) | Scenario 48, 12                                                            |
|       15 | ❌ Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng |
|       16 | ✅ Pass      | 200 (phòng bận), 409 (đặt) | Scenario 48, 12                                                            |
|       17 | ❌ Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng |
|       18 | ❌ Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng |
|       19 | ⚪ Chưa chạy | -                          | Cần gửi hai request song song, trái quy tắc chạy tuần tự                   |
|       20 | ✅ Pass      | 409                        | Scenario 12                                                                |
|       21 | ❌ Fail      | 201                        | Scenario 13. Phòng bị đặt đôi                                              |
|       22 | ❌ Fail      | 409                        | Scenario 16. Body rỗng, không có thông báo                                 |
|       23 | ❌ Fail      | 201                        | Scenario 14. Đã tạo booking ở phòng không có thật                          |
|       24 | ✅ Pass      | 400                        | Scenario 15                                                                |
|       25 | ✅ Pass      | 400                        | Scenario 15                                                                |
|       26 | ✅ Pass      | 400                        | Scenario 15                                                                |
|       27 | ✅ Pass      | 200                        | Scenario 43                                                                |
|       28 | ✅ Pass      | 200                        | Scenario 44                                                                |
|       29 | ✅ Pass      | 200                        | Scenario 57                                                                |
|       30 | ✅ Pass      | 200                        | Scenario 48                                                                |
|       31 | ✅ Pass      | 200                        | Scenario 45. Trả lịch trống                                                |
|       32 | ✅ Pass      | 400                        | Scenario 46                                                                |
|       33 | ❌ Fail      | 500                        | Scenario 46. Phải là 400                                                   |
|       34 | ✅ Pass      | 400                        | Scenario 51                                                                |
|       35 | ✅ Pass      | 400                        | Scenario 51                                                                |
|       36 | ❌ Fail      | 500                        | Scenario 51. Phải là 400                                                   |
|       37 | ❌ Fail      | 200                        | Scenario 52. Phải là 400                                                   |
|       38 | ❌ Fail      | 200                        | Scenario 52. Phải là 400                                                   |
|       39 | ❌ Fail      | 200                        | Scenario 47. Lộ lịch của mọi phòng                                         |
|       40 | ❌ Fail      | 200                        | Scenario 59. Lộ booking của mọi phòng                                      |
|       41 | ✅ Pass      | 403                        | Scenario 58                                                                |
|       42 | ✅ Pass      | 403                        | Scenario 58                                                                |
|       43 | ✅ Pass      | 201                        | Scenario 1                                                                 |
|       44 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       45 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       46 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       47 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       48 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       49 | ✅ Pass      | 201                        | Scenario 7                                                                 |
|       50 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       51 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       52 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       53 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       54 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       55 | ✅ Pass      | 201                        | Scenario 10                                                                |
|       56 | ✅ Pass      | 201, 409, 409              | Scenario 12. Đặt 10 → 15 được; đêm 10 và đêm 14 đều đã khóa                |
|       57 | ✅ Pass      | 201                        | Scenario 3                                                                 |
|       58 | ✅ Pass      | 201                        | Scenario 3                                                                 |
|       59 | ✅ Pass      | 201                        | Scenario 11                                                                |
|       60 | ✅ Pass      | 201                        | Scenario 2                                                                 |
|       61 | ✅ Pass      | 201                        | Scenario 6                                                                 |
|       62 | ✅ Pass      | 400                        | Scenario 17                                                                |
|       63 | ✅ Pass      | 400                        | Scenario 17                                                                |
|       64 | ❌ Fail      | 500                        | Scenario 18. Phải là 400                                                   |
|       65 | ✅ Pass      | 409                        | Scenario 19                                                                |
|       66 | ✅ Pass      | 409                        | Scenario 19                                                                |
|       67 | ✅ Pass      | 400                        | Scenario 20                                                                |
|       68 | ✅ Pass      | 400                        | Scenario 20                                                                |
|       69 | ✅ Pass      | 400                        | Scenario 20                                                                |
|       70 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       71 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       72 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       73 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       74 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       75 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       76 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       77 | ✅ Pass      | 400                        | Scenario 21                                                                |
|       78 | ❌ Fail      | 201                        | Scenario 27. Đã tạo booking                                                |
|       79 | ✅ Pass      | 400                        | Scenario 26. Body không nêu trường sai (lỗi khi đọc JSON)                  |
|       80 | ✅ Pass      | 400                        | Scenario 26                                                                |
|       81 | ❌ Fail      | 201                        | Scenario 25. Đã tạo booking                                                |
|       82 | ✅ Pass      | 400                        | Scenario 24. Body không nêu trường sai (lỗi khi đọc JSON)                  |
|       83 | ✅ Pass      | 400                        | Scenario 24                                                                |
|       84 | ✅ Pass      | 400                        | Scenario 22                                                                |
|       85 | ✅ Pass      | 400                        | Scenario 22                                                                |
|       86 | ✅ Pass      | 400                        | Scenario 23                                                                |
|       87 | ✅ Pass      | 400                        | Scenario 23                                                                |
|       88 | ✅ Pass      | 400                        | Scenario 24                                                                |
|       89 | ✅ Pass      | 400                        | Scenario 24                                                                |
|       90 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       91 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       92 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       93 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       94 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       95 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       96 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       97 | ✅ Pass      | 400                        | Scenario 28                                                                |
|       98 | ❌ Fail      | 201                        | Scenario 30. Đã tạo booking                                                |
|       99 | ❌ Fail      | 201                        | Scenario 30. Đã tạo booking                                                |
|      100 | ✅ Pass      | 400                        | Scenario 29                                                                |
|      101 | ✅ Pass      | 400                        | Scenario 29                                                                |
|      102 | ❌ Fail      | 201                        | Scenario 31. Đã tạo booking                                                |
|      103 | ❌ Fail      | 500                        | Scenario 31. Báo lỗi máy chủ nhưng vẫn lưu booking                         |
|      104 | ✅ Pass      | 415                        | Scenario 35                                                                |
|      105 | ✅ Pass      | 415                        | Scenario 35                                                                |
|      106 | ✅ Pass      | 400                        | Scenario 36                                                                |
|      107 | ✅ Pass      | 400                        | Scenario 36                                                                |
|      108 | ✅ Pass      | 400                        | Scenario 37                                                                |
|      109 | ❌ Fail      | 406                        | Scenario 39. Báo 406 nhưng vẫn lưu booking                                 |
|      110 | ❌ Fail      | 400                        | Scenario 33. Có nêu lỗi, nhưng lộ tên class và SQLException                |
|      111 | ❌ Fail      | 409, 409, 400, 406, 500    | Scenario 61 đạt; 39 và 31 lưu nhầm booking (xem dưới bảng)                 |
|      112 | ✅ Pass      | 200                        | Scenario 54                                                                |
|      113 | ✅ Pass      | 403                        | Scenario 55                                                                |
|      114 | ✅ Pass      | 403                        | Scenario 55                                                                |
|      115 | ✅ Pass      | 404                        | Scenario 56                                                                |
|      116 | ✅ Pass      | 404                        | Scenario 56                                                                |
|      117 | ✅ Pass      | 201                        | Scenario 60                                                                |
|      118 | ✅ Pass      | 200                        | Scenario 53                                                                |
|      119 | ✅ Pass      | 200                        | Scenario 53                                                                |
|      120 | ✅ Pass      | 200                        | Scenario 53                                                                |
|      121 | ✅ Pass      | 201                        | Scenario 53                                                                |
|      122 | ✅ Pass      | 409                        | Scenario 61                                                                |
|      123 | ✅ Pass      | 409                        | Scenario 61                                                                |
|      124 | ✅ Pass      | 400                        | Scenario 61                                                                |
|      125 | ⚪ Chưa chạy | -                          | Cần tự dựng hệ thống bằng Docker                                           |
|      126 | ⚪ Chưa chạy | -                          | Kiểm trên giao diện web                                                    |
|      127 | ⚪ Chưa chạy | -                          | Kiểm trên giao diện web                                                    |
|      128 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      129 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      130 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      131 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      132 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      133 | ✅ Pass      | 405                        | Scenario 34                                                                |
|      134 | ✅ Pass      | 406                        | Scenario 65                                                                |

**STT 111:** kiểm "bị từ chối thì không lưu gì". Scenario 61 đạt. Scenario 39 (báo 406) và scenario 31 (email 256 ký tự, báo 500) báo lỗi nhưng vẫn lưu booking, nên tính là Fail.

## 6. Minh chứng của từng lỗi

Dữ liệu thật lấy từ `logs/api-evidence.log`, lượt chạy 31/12/2026 lúc 10:22.

### P0 · 47. SQL injection ở API lịch, không cần đăng nhập

- **Mong đợi:** Từ chối (400); không lộ lịch phòng khác
- **Thực tế:** Vẫn trả về (200); lộ lịch của mọi phòng
- **Ảnh hưởng:** Ai cũng xem được lịch của mọi phòng (không có tên khách).

```text
Gửi đi:     GET /api/booking/summary?roomid=1%20OR%201=1
Web trả về: 200 {"bookings":[{"bookingDates":{"checkin":"2026-02-01","checkout":"2026-02-05"}},{"bookingDates":{"checkin":"2026-02-02","checkout":"2026-02-04"}},{"bookingDates":{"checkin":"2026-03-01","checkout":"2026-03-05"}},{"bookingDates":{"checkin":"2026-12-31","checkout":"2027-01-01"}},{"bookingDates":{"checkin":"2027-12-30","checkout":"2027-12-31"}},{"bookingDates":{"checkin":"2027-... (đã rút gọn)
```

### P1 · 13. Gửi kèm bookingid của booking A thì đặt đè được lên lịch của A

- **Mong đợi:** Từ chối (409); phòng vẫn có 1 booking
- **Thực tế:** Vẫn đặt được (201); phòng có 2 booking cùng ngày
- **Ảnh hưởng:** Phòng bị đặt đôi, không cần đăng nhập cũng làm được.

```text
Gửi đi:     POST /api/booking
            {"roomid":41,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"},"bookingid":6}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"},"bookingid":7,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":41},"bookingid":7}

Gửi đi:     GET /api/booking/summary?roomid=41
Web trả về: 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-15"}},{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-15"}}]}
```

### P2 · 5. Ngày trả bằng ngày nhận của booking A vẫn bị coi là trùng

- **Mong đợi:** Đặt được, vì khách mới trả phòng đúng ngày khách A đến
- **Thực tế:** Bị từ chối (409)
- **Ảnh hưởng:** Khách không đặt được phòng còn trống. Chiều ngược lại (nhận phòng đúng ngày A trả) thì đặt được.

```text
Phòng 71 đang có booking từ 2028-01-10 đến 2028-01-15
Gửi đi:     POST /api/booking
            {"roomid":71,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-08","checkout":"2028-01-10"}}
Web trả về: 409 (không có nội dung)
```

### P2 · 14. Đặt được phòng không tồn tại

- **Mong đợi:** Từ chối (4xx); không tạo booking
- **Thực tế:** Vẫn đặt được (201) ở phòng 999999
- **Ảnh hưởng:** Sinh booking không gắn với phòng nào.

```text
Gửi đi:     POST /api/booking
            {"roomid":999999,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-18","checkout":"2028-01-20"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-18","checkout":"2028-01-20"},"bookingid":9,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":999999},"bookingid":9}
```

### P2 · 18. Thiếu phần ngày ở thì lỗi máy chủ

- **Mong đợi:** Từ chối (400)
- **Thực tế:** Lỗi máy chủ (500)
- **Ảnh hưởng:** Khách tưởng web hỏng, trong khi chỉ là gửi thiếu ngày.

```text
Gửi đi:     POST /api/booking
            {"roomid":28,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002"}
Web trả về: 500 {"timestamp":"2026-12-31T03:23:32.253Z","status":500,"error":"Internal Server Error","path":"/booking/"}
```

### P2 · 25. Không gửi điện thoại vẫn đặt được

- **Mong đợi:** Từ chối (400); nêu rõ trường sai
- **Thực tế:** Vẫn đặt được (201)
- **Ảnh hưởng:** Có booking nhưng không có số điện thoại để liên lạc.

```text
Gửi đi:     POST /api/booking
            {"roomid":30,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":37,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":30},"bookingid":37}
```

### P2 · 27. Không gửi email vẫn đặt được

- **Mong đợi:** Từ chối (400); nêu rõ trường sai
- **Thực tế:** Vẫn đặt được (201)
- **Ảnh hưởng:** Có booking nhưng không có email để liên lạc.

```text
Gửi đi:     POST /api/booking
            {"roomid":31,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":38,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":31},"bookingid":38}
```

### P2 · 39. Báo 406 nhưng vẫn lưu booking

- **Mong đợi:** Từ chối (406); không lưu booking
- **Thực tế:** Báo từ chối (406) nhưng vẫn lưu booking
- **Ảnh hưởng:** Khách tưởng thất bại, trong khi phòng đã bị giữ.

```text
Gửi đi:     POST /api/booking
            Accept: application/xml
            {"roomid":13,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 406 (không có nội dung)

Gửi đi:     GET /api/booking/summary?roomid=13
Web trả về: 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}]}
```

### P2 · 49. Tra phòng bận bỏ sót phòng chỉ bận một phần

- **Mong đợi:** Phòng nằm trong danh sách bận
- **Thực tế:** Phòng không có trong danh sách bận
- **Ảnh hưởng:** Phòng đã có khách vẫn hiện là trống.

```text
Phòng 118 đang có booking từ 2028-01-10 đến 2028-01-15
Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-11&checkout=2028-01-13
Web trả về: 200 []

Phòng 121 đang có booking từ 2028-01-10 đến 2028-01-15
Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-08&checkout=2028-01-12
Web trả về: 200 [{"roomid":2}]

Phòng 123 đang có booking từ 2028-01-10 đến 2028-01-15
Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-13&checkout=2028-01-18
Web trả về: 200 []
```

### P3 · 16. Từ chối do trùng lịch nhưng không có thông báo

- **Mong đợi:** Từ chối (409); có kèm thông báo
- **Thực tế:** Từ chối (409) nhưng không có thông báo
- **Ảnh hưởng:** Khách không biết vì sao không đặt được.

```text
Phòng 43 đang có booking từ 2028-01-10 đến 2028-01-15
Gửi đi:     POST /api/booking
            {"roomid":43,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"}}
Web trả về: 409 (không có nội dung)
```

### P3 · 30. Email có dấu tiếng Việt hoặc tên miền thiếu đuôi vẫn được nhận

- **Mong đợi:** Từ chối (400); nêu rõ trường sai
- **Thực tế:** Vẫn đặt được (201), cả 2 trường hợp
- **Ảnh hưởng:** Lưu email khó dùng để liên lạc.

```text
Gửi đi:     POST /api/booking
            {"roomid":63,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"huỳ@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":39,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":63},"bookingid":39}

Gửi đi:     POST /api/booking
            {"roomid":64,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"huy@example","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":40,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":64},"bookingid":40}
```

### P3 · 31. Email dài hơn 254 ký tự vẫn được lưu

- **Mong đợi:** Từ chối (400); không lưu booking
- **Thực tế:** Email 255 ký tự: vẫn đặt được (201). Email 256 ký tự: lỗi máy chủ (500) nhưng vẫn lưu booking
- **Ảnh hưởng:** Trường hợp báo lỗi 500, khách tưởng thất bại và có thể đặt lại.

```text
Gửi đi:     POST /api/booking
            {"roomid":65,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb.ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc.dddddddddddddddddddddddddddddddddddddddddddddddddddddddddd.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":41,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":65},"bookingid":41}

Gửi đi:     POST /api/booking
            {"roomid":66,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb.ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc.ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 500 {"timestamp":"2026-12-31T03:26:48.370Z","status":500,"error":"Internal Server Error","path":"/booking/"}

Gửi đi:     GET /api/booking/summary?roomid=66
Web trả về: 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}]}
```

### P3 · 33. Thông báo lỗi lộ tên class và SQL trong mã nguồn

- **Mong đợi:** Từ chối (400); không lộ tên class hay SQL
- **Thực tế:** Từ chối (400) nhưng lộ tên class và SQL
- **Ảnh hưởng:** Lộ cấu trúc bên trong cho người ngoài.

```text
Gửi đi:     POST /api/booking
            {"roomid":33,"firstname":"ab","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 400 {"error":"BAD_REQUEST","errorCode":400,"errorMessage":"Validation failed for argument [0] in public org.springframework.http.ResponseEntity<com.automationintesting.model.db.CreatedBooking> com.automationintesting.api.BookingController.createBooking(com.automationintesting.model.db.Booking) throws java.sql.SQLException: [Field error in object 'booking' on field 'firstname': ... (đã rút gọn)
```

### P3 · 38. Kiểu dữ liệu gần đúng bị tự đổi

- **Mong đợi:** Từ chối (400)
- **Thực tế:** Vẫn đặt được (201), cả 2 trường hợp
- **Ảnh hưởng:** Số phòng lẻ bị bỏ phần thập phân, tên dạng số bị đổi thành chữ, đều được đặt thành công.

```text
Gửi đi:     POST /api/booking
            {"roomid":28.5,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":35,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":28},"bookingid":35}

Gửi đi:     POST /api/booking
            {"roomid":29,"firstname":12345,"lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":36,"depositpaid":false,"firstname":"12345","lastname":"Trần Thị","roomid":29},"bookingid":36}
```

### P3 · 41. Tra phòng không tồn tại thì lỗi máy chủ

- **Mong đợi:** Báo không tìm thấy (404)
- **Thực tế:** Lỗi máy chủ (500)
- **Ảnh hưởng:** Người dùng tưởng web hỏng, trong khi chỉ là phòng không có.

```text
Gửi đi:     GET /api/room/999999
Web trả về: 500 {"timestamp":"2026-12-31T03:28:30.100Z","status":500,"error":"Internal Server Error","path":"/room/999999"}

Gửi đi:     GET /api/room/0
Web trả về: 500 {"timestamp":"2026-12-31T03:28:31.892Z","status":500,"error":"Internal Server Error","path":"/room/0"}
```

### P3 · 46. Số phòng là chữ thì lỗi máy chủ

- **Mong đợi:** Từ chối (400)
- **Thực tế:** roomid là chữ: lỗi máy chủ (500). Thiếu roomid: đạt (400)
- **Ảnh hưởng:** Người dùng tưởng web hỏng, trong khi chỉ là gửi sai số phòng.

```text
Gửi đi:     GET /api/booking/summary?roomid=abc
Web trả về: 500 {"timestamp":"2026-12-31T03:28:41.834Z","status":500,"error":"Internal Server Error","path":"/booking/summary"}
```

### P3 · 51. Ngày sai dạng thì lỗi máy chủ

- **Mong đợi:** Từ chối (400)
- **Thực tế:** Ngày là chữ: lỗi máy chủ (500). Thiếu ngày: đạt (400)
- **Ảnh hưởng:** Người dùng tưởng web hỏng, trong khi chỉ là gửi sai ngày.

```text
Gửi đi:     GET /api/booking/unavailable?checkin=abc&checkout=2028-01-15
Web trả về: 500 {"timestamp":"2026-12-31T03:29:08.882Z","status":500,"error":"Internal Server Error","path":"/booking/unavailable"}

Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-10&checkout=abc
Web trả về: 500 {"timestamp":"2026-12-31T03:29:10.694Z","status":500,"error":"Internal Server Error","path":"/booking/unavailable"}
```

### P3 · 52. Khoảng ngày vô lý vẫn trả 200

- **Mong đợi:** Từ chối (400)
- **Thực tế:** Vẫn trả về (200), danh sách trống
- **Ảnh hưởng:** Người dùng không được báo là nhập sai ngày.

```text
Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-10
Web trả về: 200 []

Gửi đi:     GET /api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-09
Web trả về: 200 []
```

### P3 · 59. SQL injection ở danh sách booking (cần đăng nhập)

- **Mong đợi:** Từ chối (400); không trả booking nào
- **Thực tế:** Vẫn trả về (200); lộ booking của nhiều phòng
- **Ảnh hưởng:** Trả booking của mọi phòng thay vì báo lỗi.

```text
Gửi đi:     GET /api/booking?roomid=1%20OR%201=1
Web trả về: 200, danh sách 24 booking của 4 phòng (không chép ra đây vì có tên khách)
```

### P3 · 63. Không gửi depositpaid vẫn đặt được

- **Mong đợi:** Từ chối (400); không lưu booking
- **Thực tế:** Không gửi: vẫn đặt được (201). Gửi null: đạt (400)
- **Ảnh hưởng:** Hệ thống tự coi là chưa đặt cọc.

```text
Gửi đi:     POST /api/booking
            {"roomid":67,"firstname":"Mai","lastname":"Trần Thị","email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
Web trả về: 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":43,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":67},"bookingid":43}
```

## 7. Ghi chú

- **Khác cột Dự kiến:** không có scenario nào trái dự kiến. Scenario 38 ghi "chưa chắc", kết quả thật là 201 ở cả 2 trường hợp.
- **Mong đợi theo file Word:** Phụ lục quy định khi hai bên khác nhau thì theo Word. Vì vậy scenario 14 và 42 kiểm 4xx, scenario 19 kiểm 400 hoặc 409, scenario 45 nhận cả 404 lẫn lịch trống, scenario 55 và 58 kiểm 401 hoặc 403.
- **Trường hợp null của email, phone, depositpaid:** web trả 400 nhưng không nêu trường nào sai. Theo prompt, các trường hợp này chỉ kiểm status và số booking nên tính là Pass (STT Word 79 và 82).
- **Chạy lại:** không có. Kết quả lấy từ đúng một lượt chạy đủ 65 scenario.
- **Dữ liệu tạm:** đã dọn hết. Riêng một phòng tạm của scenario 12 đã biến mất trước lúc dọn, vì web tự đặt lại dữ liệu định kỳ. Kết quả không bị ảnh hưởng.
