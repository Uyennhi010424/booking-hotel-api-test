# Kết quả test API Tạo Booking Hotel

| Mục                    | Nội dung                                            |
| ---------------------- | --------------------------------------------------- |
| Môi trường             | https://automationintesting.online                  |
| Cập nhật               | 31/12/2026, theo prompt 65 scenario và 134 STT Word |
| Tổng                   | 65 scenario, 156 lượt chạy theo dòng dữ liệu        |
| Bảng 1, theo scenario  | **45 Pass, 20 Fail, 0 Chưa chạy**                   |
| Bảng 2, theo file Word | **105 Pass, 25 Fail, 4 Chưa chạy** trên 134 STT     |
| Nguyên nhân Fail       | Cả 20 đều do hệ thống, không phải do script         |

## 1. Tổng hợp theo file spec

| Spec | Nội dung                           | Scenario | Pass | Fail | STT bị Fail            |
| ---- | ---------------------------------- | -------: | ---: | ---: | ---------------------- |
| 1    | Tạo booking thành công             |       11 |   10 |    1 | 5                      |
| 2    | Bị từ chối do phòng không khả dụng |        5 |    2 |    3 | 13, 14, 16             |
| 3    | Bị từ chối do thời gian lưu trú    |        4 |    3 |    1 | 18                     |
| 4    | Bị từ chối do thông tin khách      |       14 |    8 |    6 | 25, 27, 30, 31, 33, 63 |
| 5    | Bị từ chối do request sai          |        7 |    5 |    2 | 38, 39                 |
| 6    | Tra cứu phòng và lịch phòng        |       14 |    8 |    6 | 41, 46, 47, 49, 51, 52 |
| 7    | Đọc lại booking và quyền truy cập  |        7 |    6 |    1 | 59                     |
| 8    | Trọn luồng và trạng thái booking   |        3 |    3 |    0 | -                      |

## 2. Các lỗi của hệ thống

Xếp theo mức ưu tiên, P0 là nặng nhất. Ảnh hưởng và bằng chứng của từng lỗi nằm ở phần 5.

| Mức | STT | Lỗi                                                            |
| --- | --: | -------------------------------------------------------------- |
| P0  |  47 | SQL injection ở API lịch, không cần đăng nhập                  |
| P1  |  13 | Gửi kèm bookingid của booking A thì đặt đè được lên lịch của A |
| P2  |   5 | Ngày trả bằng ngày nhận của booking A vẫn bị coi là trùng      |
| P2  |  14 | Đặt được phòng không tồn tại                                   |
| P2  |  18 | Thiếu phần ngày ở thì lỗi máy chủ                              |
| P2  |  25 | Không gửi điện thoại vẫn đặt được                              |
| P2  |  27 | Không gửi email vẫn đặt được                                   |
| P2  |  39 | Báo 406 nhưng vẫn lưu booking                                  |
| P2  |  49 | Tra phòng bận bỏ sót phòng chỉ bận một phần                    |
| P3  |  16 | Từ chối do trùng lịch nhưng không có thông báo                 |
| P3  |  30 | Email có dấu tiếng Việt hoặc tên miền thiếu đuôi vẫn được nhận |
| P3  |  31 | Email dài hơn 254 ký tự vẫn được lưu                           |
| P3  |  33 | Thông báo lỗi lộ tên class và SQL trong mã nguồn               |
| P3  |  38 | Kiểu dữ liệu gần đúng bị tự đổi                                |
| P3  |  41 | Tra phòng không tồn tại thì lỗi máy chủ                        |
| P3  |  46 | Số phòng là chữ thì lỗi máy chủ                                |
| P3  |  51 | Ngày sai dạng thì lỗi máy chủ                                  |
| P3  |  52 | Khoảng ngày vô lý vẫn trả 200                                  |
| P3  |  59 | SQL injection ở danh sách booking (cần đăng nhập)              |
| P3  |  63 | Không gửi depositpaid vẫn đặt được                             |

## 3. Bảng 1: Kết quả theo scenario

- **OK** nghĩa là: trả 201, thông tin trả về đúng như đã gửi, lịch phòng có khoảng ngày mới.
- **Booking A** là booking tạo trước ở phòng tạm, từ ngày 10 đến ngày 15.
- **Phòng tạm** do test tự tạo rồi tự xóa.

### Spec 1: Tạo booking thành công

File: [tao_booking_thanh_cong.spec](specs/tao_booking_thanh_cong.spec)

| STT | Scenario                                    | Mong đợi                                     | Thực tế                                                             | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------- | ------- | ------------ |
|   1 | Phòng còn trống và thông tin hợp lệ         | OK                                           | Cả 2 dòng 201, đúng như đã gửi                                      | Pass    | Có           |
|   2 | Phòng chưa có booking nào                   | OK; summary từ 0 lên 1                       | 201; lịch từ 0 lên 1 booking                                        | Pass    | Có           |
|   3 | Lưu trú 1 đêm rồi đặt tiếp từ đúng ngày trả | Cả hai OK                                    | Cả hai 201; phòng có 2 booking                                      | Pass    | Có           |
|   4 | Khoảng mới không trùng booking A            | OK; phòng có 2 booking                       | Cả 3 dòng 201; phòng có 2 booking                                   | Pass    | Có           |
|   5 | Ngày trả bằng ngày nhận của booking A       | OK                                           | 409, body rỗng; phòng vẫn 1 booking                                 | Fail    | Có           |
|   6 | Cùng ngày với A nhưng khác phòng            | OK ở phòng thứ hai; lịch phòng tạm không đổi | Phòng thứ hai trả 201; phòng tạm vẫn 1 booking, không lẫn danh sách | Pass    | Có           |
|   7 | Thông tin khách ở đúng giá trị biên         | OK                                           | Cả 6 dòng 201                                                       | Pass    | Có           |
|   8 | Họ tên có dấu, dấu nháy, gạch nối           | OK; tên lưu đúng từng ký tự                  | Cả 3 dòng 201; tên lưu đúng từng ký tự                              | Pass    | Có           |
|   9 | Họ tên chứa chuỗi kiểu tấn công             | OK; lưu nguyên văn; summary vẫn 200          | Cả 2 dòng 201; lưu nguyên văn; lịch vẫn 200                         | Pass    | Có           |
|  10 | Email hợp lệ theo nhiều dạng                | OK                                           | Cả 6 dòng 201                                                       | Pass    | Có           |
|  11 | Gửi thêm bookingid hoặc field lạ            | OK; mã mới; A không bị ghi đè                | Cả 2 dòng 201; mã mới; A không đổi                                  | Pass    | Có           |

### Spec 2: Bị từ chối do phòng không khả dụng

File: [tao_booking_bi_tu_choi_phong.spec](specs/tao_booking_bi_tu_choi_phong.spec)

| STT | Scenario                                       | Mong đợi                 | Thực tế                             | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------------- | ------------------------ | ----------------------------------- | ------- | ------------ |
|  12 | Khoảng mới giao với booking A                  | 409; phòng vẫn 1 booking | Cả 10 dòng 409; phòng vẫn 1 booking | Pass    | Có           |
|  13 | Gửi kèm bookingid của chính booking đang trùng | 409                      | 201; phòng có 2 booking cùng ngày   | Fail    | Có           |
|  14 | roomid không tồn tại                           | 4xx; không tạo booking   | 201, tạo booking ở phòng 999999     | Fail    | Có           |
|  15 | Thiếu roomid hoặc roomid không dương           | 400; đúng lý do          | Cả 3 dòng 400, đúng lý do           | Pass    | Có           |
|  16 | Bị từ chối do trùng lịch thì có thông báo      | 409 và $.error tồn tại   | 409, body rỗng                      | Fail    | Có           |

### Spec 3: Bị từ chối do thời gian lưu trú

File: [tao_booking_bi_tu_choi_ngay.spec](specs/tao_booking_bi_tu_choi_ngay.spec)

| STT | Scenario                              | Mong đợi              | Thực tế                             | Kết quả | Khớp dự kiến |
| --: | ------------------------------------- | --------------------- | ----------------------------------- | ------- | ------------ |
|  17 | Thiếu ngày nhận hoặc ngày trả         | 400; must not be null | Cả 6 dòng 400, must not be null     | Pass    | Có           |
|  18 | Thiếu cả object bookingdates          | 400                   | 500 Internal Server Error           | Fail    | Có           |
|  19 | Ngày trả không sau ngày nhận          | 400 hoặc 409          | Cả 2 dòng 409                       | Pass    | Có           |
|  20 | Ngày sai định dạng hoặc không tồn tại | 400                   | Cả 4 dòng 400, không có fieldErrors | Pass    | Có           |

### Spec 4: Bị từ chối do thông tin khách

File: [tao_booking_bi_tu_choi_thong_tin.spec](specs/tao_booking_bi_tu_choi_thong_tin.spec)

| STT | Scenario                                         | Mong đợi                                 | Thực tế                                                           | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------------ | ---------------------------------------- | ----------------------------------------------------------------- | ------- | ------------ |
|  21 | Thiếu firstname hoặc lastname                    | 400; should not be blank                 | Cả 8 dòng 400, đúng lý do                                         | Pass    | Có           |
|  22 | firstname ngoài 3–18 ký tự                       | 400; size must be between 3 and 18       | Cả 2 dòng 400, đúng lý do                                         | Pass    | Có           |
|  23 | lastname ngoài 3–30 ký tự                        | 400; size must be between 3 and 30       | Cả 2 dòng 400, đúng lý do                                         | Pass    | Có           |
|  24 | phone ngoài 11–21 ký tự hoặc rỗng                | 400                                      | Cả 4 dòng 400; dòng null không có fieldErrors                     | Pass    | Có           |
|  25 | Không gửi phone                                  | 400                                      | 201, đã lưu booking                                               | Fail    | Có           |
|  26 | Email rỗng hoặc null                             | 400                                      | Cả 2 dòng 400; dòng null không có fieldErrors                     | Pass    | Có           |
|  27 | Không gửi email                                  | 400                                      | 201, đã lưu booking                                               | Fail    | Có           |
|  28 | Email sai cấu trúc                               | 400; đúng lý do                          | Cả 9 dòng 400, đúng lý do                                         | Pass    | Có           |
|  29 | Một phần của email quá dài                       | 400                                      | Cả 2 dòng 400, đúng lý do                                         | Pass    | Có           |
|  30 | Email có dấu tiếng Việt hoặc tên miền thiếu đuôi | 400                                      | Cả 2 dòng 201, đã lưu booking                                     | Fail    | Có           |
|  31 | Cả địa chỉ email dài hơn 254 ký tự               | 400; không tạo booking                   | 255: 201. 256: 500 nhưng đã lưu booking                           | Fail    | Có           |
|  32 | Nhiều trường sai cùng lúc                        | 400; fieldErrors có lỗi của cả hai       | 400; có lỗi của cả hai trường                                     | Pass    | Có           |
|  33 | Bị từ chối thì không lộ chi tiết nội bộ          | 400, nêu lỗi; không lộ tên class hay SQL | 400, có nêu lỗi; nhưng lộ com.automationintesting và SQLException | Fail    | Có           |
|  63 | Không gửi depositpaid hoặc gửi null              | 400; không tạo booking                   | Không gửi: 201 (fail). null: 400 (đạt)                            | Fail    | Có           |

### Spec 5: Bị từ chối do request sai

File: [tao_booking_bi_tu_choi_request.spec](specs/tao_booking_bi_tu_choi_request.spec)

| STT | Scenario                               | Mong đợi                 | Thực tế                           | Kết quả | Khớp dự kiến |
| --: | -------------------------------------- | ------------------------ | --------------------------------- | ------- | ------------ |
|  34 | Dùng sai HTTP method                   | 405; dữ liệu không đổi   | Cả 6 API 405; booking A không đổi | Pass    | Có           |
|  35 | Content-Type thiếu hoặc sai            | 415; không tạo booking   | Cả 2 dòng 415; phòng 0 booking    | Pass    | Có           |
|  36 | Body rỗng hoặc JSON sai cú pháp        | 400                      | Cả 2 dòng 400                     | Pass    | Có           |
|  37 | Field sai kiểu dữ liệu                 | 400                      | Cả 3 dòng 400                     | Pass    | Có           |
|  38 | Kiểu gần đúng bị ép ngầm               | 400                      | Cả 2 dòng 201, đã lưu booking     | Fail    | Có           |
|  39 | Client yêu cầu Accept: application/xml | 406; phòng vẫn 0 booking | 406 nhưng đã lưu booking          | Fail    | Có           |
|  65 | GET với Accept: application/xml        | 406                      | 406, body rỗng                    | Pass    | Có           |

### Spec 6: Tra cứu phòng và lịch phòng

File: [tra_cuu_phong_va_lich.spec](specs/tra_cuu_phong_va_lich.spec)

| STT | Scenario                                       | Mong đợi                             | Thực tế                                     | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------------- | ------------------------------------ | ------------------------------------------- | ------- | ------------ |
|  40 | Tra phòng tồn tại                              | 200; đủ trường, đúng kiểu            | Phòng 1, 2, 3 đều 200, đủ trường, đúng kiểu | Pass    | Có           |
|  41 | Tra phòng không tồn tại                        | 404; không có dữ liệu phòng          | Cả 2 dòng 500                               | Fail    | Có           |
|  42 | id phòng sai định dạng                         | 4xx; không có dữ liệu phòng          | Cả 3 dòng 404                               | Pass    | Có           |
|  43 | Xem lịch phòng chưa có booking                 | 200; $.bookings rỗng                 | 200; lịch trống                             | Pass    | Có           |
|  44 | Xem lịch phòng có nhiều booking                | 200; đủ 2 khoảng; không có tên khách | 200; đủ 2 khoảng; không có tên khách        | Pass    | Có           |
|  45 | Xem lịch phòng không tồn tại                   | 404, hoặc 200 với lịch trống         | 200; lịch trống                             | Pass    | Có           |
|  46 | roomid của lịch bị thiếu hoặc là chữ           | 400                                  | Thiếu: 400 (đạt); abc: 500                  | Fail    | Có           |
|  47 | roomid của lịch chứa mã SQL                    | 400                                  | 200; trả lịch của mọi phòng                 | Fail    | Có           |
|  48 | Khoảng tra bao trọn booking A                  | 200; có phòng tạm, không lặp         | Cả 2 dòng 200; có phòng tạm đúng 1 lần      | Pass    | Có           |
|  49 | Khoảng tra chỉ giao một phần booking A         | 200; có phòng tạm                    | Cả 3 dòng 200 nhưng không có phòng tạm      | Fail    | Có           |
|  50 | Khoảng tra không chạm booking A                | 200; không có phòng tạm              | Cả 4 dòng 200; không có phòng tạm           | Pass    | Có           |
|  51 | Tra phòng bận thiếu ngày hoặc ngày sai dạng    | 400                                  | Thiếu ngày: 400 (đạt); chữ: 500             | Fail    | Có           |
|  52 | Tra phòng bận với ngày trả không sau ngày nhận | 400                                  | Cả 2 dòng 200, danh sách rỗng               | Fail    | Có           |
|  53 | Gửi token sai tới API công khai                | Như khi không gửi token              | Cả 4 API trả như khi không gửi token        | Pass    | Có           |

### Spec 7: Đọc lại booking và quyền truy cập

File: [doc_lai_booking.spec](specs/doc_lai_booking.spec)

| STT | Scenario                                         | Mong đợi                                     | Thực tế                                           | Kết quả | Khớp dự kiến |
| --: | ------------------------------------------------ | -------------------------------------------- | ------------------------------------------------- | ------- | ------------ |
|  54 | Đọc booking theo id bằng token hợp lệ            | 200; khớp đã gửi                             | 200; khớp đã gửi; không có email, phone           | Pass    | Có           |
|  55 | Đọc booking không có token hoặc token sai        | 401 hoặc 403; không có dữ liệu khách         | Cả 2 dòng 403, body rỗng                          | Pass    | Có           |
|  56 | id booking không tồn tại hoặc là chữ             | 404                                          | Cả 2 dòng 404                                     | Pass    | Có           |
|  57 | Lấy danh sách theo phòng bằng token hợp lệ       | 200; đúng 2 booking của phòng tạm, khớp lịch | 200; đúng 2 booking, đều của phòng tạm, khớp lịch | Pass    | Có           |
|  58 | Lấy danh sách không có token hoặc token sai      | 401 hoặc 403; không có dữ liệu khách         | Cả 4 cách gọi 403, body rỗng                      | Pass    | Có           |
|  59 | roomid của danh sách chứa mã SQL                 | 400                                          | 200; trả booking của mọi phòng                    | Fail    | Có           |
|  64 | Lấy danh sách không kèm roomid bằng token hợp lệ | 200; có booking A                            | 200; có booking A                                 | Pass    | Có           |

### Spec 8: Trọn luồng và trạng thái booking

File: [luong_dat_phong.spec](specs/luong_dat_phong.spec)

| STT | Scenario                                 | Mong đợi                               | Thực tế                                | Kết quả | Khớp dự kiến |
| --: | ---------------------------------------- | -------------------------------------- | -------------------------------------- | ------- | ------------ |
|  60 | Đặt phòng trọn luồng thành công          | Khớp ở mọi API                         | 201; khớp ở mọi API                    | Pass    | Có           |
|  61 | Yêu cầu bị từ chối thì dữ liệu không đổi | 409, 409, 400; vẫn đúng 1 booking là A | 409, 409, 400; vẫn đúng 1 booking là A | Pass    | Có           |
|  62 | Xóa booking thì đặt lại được             | 403 → 202 → lịch trống → 201           | 403, 202, lịch trống, 201              | Pass    | Có           |

## 4. Bảng 2: Kết quả theo file Word

Đủ 134 STT, để chép vào cột "Kết quả" của file Word.

- Status ghi theo thứ tự các lần gọi. "Phòng bận" là API tra phòng bận, "đặt" là API đặt phòng.
- Không truy cập được database của web, nên phần "database" được kiểm thay bằng lịch phòng và danh sách booking.

| STT Word | Kết quả   | Status thực tế             | Ghi chú                                                                                                                                                    |
| -------: | --------- | -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
|        1 | Pass      | 200                        | Scenario 40                                                                                                                                                |
|        2 | Pass      | 200                        | Scenario 40                                                                                                                                                |
|        3 | Pass      | 200                        | Scenario 40                                                                                                                                                |
|        4 | Fail      | 500                        | Scenario 41. Phải là 404                                                                                                                                   |
|        5 | Fail      | 500                        | Scenario 41. Phải là 404                                                                                                                                   |
|        6 | Pass      | 404                        | Scenario 42                                                                                                                                                |
|        7 | Pass      | 404                        | Scenario 42                                                                                                                                                |
|        8 | Pass      | 404                        | Scenario 42                                                                                                                                                |
|        9 | Pass      | 200 (phòng bận), 201 (đặt) | Scenario 60                                                                                                                                                |
|       10 | Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                                                                                                             |
|       11 | Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                                                                                                             |
|       12 | Fail      | 200 (phòng bận), 409 (đặt) | Scenario 50, 5. Tra phòng bận đúng; đặt phòng bị từ chối nhầm                                                                                              |
|       13 | Pass      | 200 (phòng bận), 201 (đặt) | Scenario 50, 4                                                                                                                                             |
|       14 | Pass      | 200 (phòng bận), 409 (đặt) | Scenario 48, 12                                                                                                                                            |
|       15 | Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng                                                                                 |
|       16 | Pass      | 200 (phòng bận), 409 (đặt) | Scenario 48, 12                                                                                                                                            |
|       17 | Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng                                                                                 |
|       18 | Fail      | 200 (phòng bận), 409 (đặt) | Scenario 49, 12. Đặt phòng bị từ chối đúng; tra phòng bận lại bỏ sót phòng                                                                                 |
|       19 | Chưa chạy | -                          | Cần gửi hai request song song, trái quy tắc chạy tuần tự                                                                                                   |
|       20 | Pass      | 409                        | Scenario 12                                                                                                                                                |
|       21 | Fail      | 201                        | Scenario 13. Phòng bị đặt đôi                                                                                                                              |
|       22 | Fail      | 409                        | Scenario 16. Body rỗng, không có thông báo                                                                                                                 |
|       23 | Fail      | 201                        | Scenario 14. Đã tạo booking ở phòng không có thật                                                                                                          |
|       24 | Pass      | 400                        | Scenario 15                                                                                                                                                |
|       25 | Pass      | 400                        | Scenario 15                                                                                                                                                |
|       26 | Pass      | 400                        | Scenario 15                                                                                                                                                |
|       27 | Pass      | 200                        | Scenario 43                                                                                                                                                |
|       28 | Pass      | 200                        | Scenario 44                                                                                                                                                |
|       29 | Pass      | 200                        | Scenario 57                                                                                                                                                |
|       30 | Pass      | 200                        | Scenario 48                                                                                                                                                |
|       31 | Pass      | 200                        | Scenario 45. Trả lịch trống                                                                                                                                |
|       32 | Pass      | 400                        | Scenario 46                                                                                                                                                |
|       33 | Fail      | 500                        | Scenario 46. Phải là 400                                                                                                                                   |
|       34 | Pass      | 400                        | Scenario 51                                                                                                                                                |
|       35 | Pass      | 400                        | Scenario 51                                                                                                                                                |
|       36 | Fail      | 500                        | Scenario 51. Phải là 400                                                                                                                                   |
|       37 | Fail      | 200                        | Scenario 52. Phải là 400                                                                                                                                   |
|       38 | Fail      | 200                        | Scenario 52. Phải là 400                                                                                                                                   |
|       39 | Fail      | 200                        | Scenario 47. Lộ lịch của mọi phòng                                                                                                                         |
|       40 | Fail      | 200                        | Scenario 59. Lộ booking của mọi phòng                                                                                                                      |
|       41 | Pass      | 403                        | Scenario 58                                                                                                                                                |
|       42 | Pass      | 403                        | Scenario 58                                                                                                                                                |
|       43 | Pass      | 201                        | Scenario 1                                                                                                                                                 |
|       44 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       45 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       46 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       47 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       48 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       49 | Pass      | 201                        | Scenario 7                                                                                                                                                 |
|       50 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       51 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       52 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       53 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       54 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       55 | Pass      | 201                        | Scenario 10                                                                                                                                                |
|       56 | Pass      | 201, 409, 409              | Scenario 12. Đặt 10 → 15 được; đêm 10 và đêm 14 đều đã khóa                                                                                                |
|       57 | Pass      | 201                        | Scenario 3                                                                                                                                                 |
|       58 | Pass      | 201                        | Scenario 3                                                                                                                                                 |
|       59 | Pass      | 201                        | Scenario 11                                                                                                                                                |
|       60 | Pass      | 201                        | Scenario 2. Database kiểm thay bằng lịch và danh sách booking                                                                                              |
|       61 | Pass      | 201                        | Scenario 6                                                                                                                                                 |
|       62 | Pass      | 400                        | Scenario 17                                                                                                                                                |
|       63 | Pass      | 400                        | Scenario 17                                                                                                                                                |
|       64 | Fail      | 500                        | Scenario 18. Phải là 400                                                                                                                                   |
|       65 | Pass      | 409                        | Scenario 19                                                                                                                                                |
|       66 | Pass      | 409                        | Scenario 19                                                                                                                                                |
|       67 | Pass      | 400                        | Scenario 20                                                                                                                                                |
|       68 | Pass      | 400                        | Scenario 20                                                                                                                                                |
|       69 | Pass      | 400                        | Scenario 20                                                                                                                                                |
|       70 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       71 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       72 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       73 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       74 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       75 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       76 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       77 | Pass      | 400                        | Scenario 21                                                                                                                                                |
|       78 | Fail      | 201                        | Scenario 27. Đã tạo booking                                                                                                                                |
|       79 | Pass      | 400                        | Scenario 26. Body không nêu trường sai (lỗi khi đọc JSON)                                                                                                  |
|       80 | Pass      | 400                        | Scenario 26                                                                                                                                                |
|       81 | Fail      | 201                        | Scenario 25. Đã tạo booking                                                                                                                                |
|       82 | Pass      | 400                        | Scenario 24. Body không nêu trường sai (lỗi khi đọc JSON)                                                                                                  |
|       83 | Pass      | 400                        | Scenario 24                                                                                                                                                |
|       84 | Pass      | 400                        | Scenario 22                                                                                                                                                |
|       85 | Pass      | 400                        | Scenario 22                                                                                                                                                |
|       86 | Pass      | 400                        | Scenario 23                                                                                                                                                |
|       87 | Pass      | 400                        | Scenario 23                                                                                                                                                |
|       88 | Pass      | 400                        | Scenario 24                                                                                                                                                |
|       89 | Pass      | 400                        | Scenario 24                                                                                                                                                |
|       90 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       91 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       92 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       93 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       94 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       95 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       96 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       97 | Pass      | 400                        | Scenario 28                                                                                                                                                |
|       98 | Fail      | 201                        | Scenario 30. Đã tạo booking                                                                                                                                |
|       99 | Fail      | 201                        | Scenario 30. Đã tạo booking                                                                                                                                |
|      100 | Pass      | 400                        | Scenario 29                                                                                                                                                |
|      101 | Pass      | 400                        | Scenario 29                                                                                                                                                |
|      102 | Fail      | 201                        | Scenario 31. Đã tạo booking                                                                                                                                |
|      103 | Fail      | 500                        | Scenario 31. Báo lỗi máy chủ nhưng vẫn lưu booking                                                                                                         |
|      104 | Pass      | 415                        | Scenario 35                                                                                                                                                |
|      105 | Pass      | 415                        | Scenario 35                                                                                                                                                |
|      106 | Pass      | 400                        | Scenario 36                                                                                                                                                |
|      107 | Pass      | 400                        | Scenario 36                                                                                                                                                |
|      108 | Pass      | 400                        | Scenario 37                                                                                                                                                |
|      109 | Fail      | 406                        | Scenario 39. Báo 406 nhưng vẫn lưu booking                                                                                                                 |
|      110 | Fail      | 400                        | Scenario 33. Có nêu lỗi, nhưng lộ tên class và SQLException                                                                                                |
|      111 | Fail      | 409, 409, 400, 406, 500    | Scenario 61, 39, 31. Scenario 61 đạt. Hai case 39 và 31 (email 256 ký tự) báo lỗi nhưng vẫn lưu booking. Database kiểm thay bằng lịch và danh sách booking |
|      112 | Pass      | 200                        | Scenario 54                                                                                                                                                |
|      113 | Pass      | 403                        | Scenario 55                                                                                                                                                |
|      114 | Pass      | 403                        | Scenario 55                                                                                                                                                |
|      115 | Pass      | 404                        | Scenario 56                                                                                                                                                |
|      116 | Pass      | 404                        | Scenario 56                                                                                                                                                |
|      117 | Pass      | 201                        | Scenario 60. Database kiểm thay bằng lịch và danh sách booking                                                                                             |
|      118 | Pass      | 200                        | Scenario 53                                                                                                                                                |
|      119 | Pass      | 200                        | Scenario 53                                                                                                                                                |
|      120 | Pass      | 200                        | Scenario 53                                                                                                                                                |
|      121 | Pass      | 201                        | Scenario 53                                                                                                                                                |
|      122 | Pass      | 409                        | Scenario 61. Database kiểm thay bằng lịch và danh sách booking                                                                                             |
|      123 | Pass      | 409                        | Scenario 61. Database kiểm thay bằng lịch và danh sách booking                                                                                             |
|      124 | Pass      | 400                        | Scenario 61. Database kiểm thay bằng lịch và danh sách booking                                                                                             |
|      125 | Chưa chạy | -                          | Cần tự dựng hệ thống bằng Docker                                                                                                                           |
|      126 | Chưa chạy | -                          | Kiểm trên giao diện web                                                                                                                                    |
|      127 | Chưa chạy | -                          | Kiểm trên giao diện web                                                                                                                                    |
|      128 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      129 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      130 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      131 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      132 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      133 | Pass      | 405                        | Scenario 34                                                                                                                                                |
|      134 | Pass      | 406                        | Scenario 65                                                                                                                                                |

## 5. Bằng chứng của từng lỗi

Lấy từ log chạy thật. `>` là dữ liệu gửi đi, `<` là kết quả nhận về.

### P0 · 47. SQL injection ở API lịch, không cần đăng nhập

**Ảnh hưởng:** Lộ lịch của mọi phòng (không có tên khách).

```text
> GET /api/booking/summary?roomid=1%20OR%201=1
< 200 {"bookings":[{"bookingDates":{"checkin":"2026-02-01","checkout":"2026-02-05"}},{"bookingDates":{"checkin":"2026-02-02","checkout":"2026-02-04"}},{"bookingDates":{"checkin":"2026-03-01","checkout":"2026-03-05"}},{"bookingDates":{"checkin":"2026-12-30","checkout":"2026-12-31"}},{"bookingDates":{"checkin":"2027-01-01","checkout...
```

### P1 · 13. Gửi kèm bookingid của booking A thì đặt đè được lên lịch của A

**Ảnh hưởng:** Phòng bị đặt đôi, không cần đăng nhập cũng làm được.

```text
> POST /api/booking
> {"roomid":31,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"},"bookingid":38}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"},"bookingid":39,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":31},"bookingid":39}
```

Lịch phòng ngay sau đó:

```text
< 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-15"}},{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-15"}}]}
```

### P2 · 5. Ngày trả bằng ngày nhận của booking A vẫn bị coi là trùng

**Ảnh hưởng:** Khách không đặt được phòng còn trống. Chiều ngược lại (nhận phòng đúng ngày A trả) thì đặt được.

```text
> POST /api/booking
> {"roomid":4,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-08","checkout":"2028-01-10"}}
< 409  (body rỗng)
```

### P2 · 14. Đặt được phòng không tồn tại

**Ảnh hưởng:** Sinh booking không gắn với phòng nào.

```text
> POST /api/booking
> {"roomid":999999,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-18","checkout":"2028-01-20"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-18","checkout":"2028-01-20"},"bookingid":41,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":999999},"bookingid":41}
```

### P2 · 18. Thiếu phần ngày ở thì lỗi máy chủ

**Ảnh hưởng:** Phải là lỗi dữ liệu 400, không phải 500.

```text
> POST /api/booking
> {"roomid":47,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002"}
< 500 {"timestamp":"2026-12-30T21:58:08.890Z","status":500,"error":"Internal Server Error","path":"/booking/"}
```

### P2 · 25. Không gửi điện thoại vẫn đặt được

**Ảnh hưởng:** Có booking nhưng không có số điện thoại để liên lạc.

```text
> POST /api/booking
> {"roomid":60,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":57,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":60},"bookingid":57}
```

### P2 · 27. Không gửi email vẫn đặt được

**Ảnh hưởng:** Có booking nhưng không có email để liên lạc.

```text
> POST /api/booking
> {"roomid":61,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":58,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":61},"bookingid":58}
```

### P2 · 39. Báo 406 nhưng vẫn lưu booking

**Ảnh hưởng:** Khách tưởng thất bại, trong khi phòng đã bị giữ.

```text
> POST /api/booking
> Accept: application/xml
> {"roomid":99,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 406  (body rỗng)
```

Lịch phòng ngay sau đó:

```text
< 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}]}
```

### P2 · 49. Tra phòng bận bỏ sót phòng chỉ bận một phần

**Ảnh hưởng:** Phòng đã có khách vẫn hiện là trống.

```text
> GET /api/booking/unavailable?checkin=2028-01-11&checkout=2028-01-13
< 200 []

> GET /api/booking/unavailable?checkin=2028-01-08&checkout=2028-01-12
< 200 []
```

### P3 · 16. Từ chối do trùng lịch nhưng không có thông báo

**Ảnh hưởng:** Khách không biết vì sao không đặt được.

```text
> POST /api/booking
> {"roomid":33,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-15"}}
< 409  (body rỗng)
```

### P3 · 30. Email có dấu tiếng Việt hoặc tên miền thiếu đuôi vẫn được nhận

**Ảnh hưởng:** Lưu email khó dùng để liên lạc.

```text
> POST /api/booking
> {"roomid":93,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"huỳ@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":59,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":93},"bookingid":59}

> POST /api/booking
> {"roomid":94,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"huy@example","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":60,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":94},"bookingid":60}
```

### P3 · 31. Email dài hơn 254 ký tự vẫn được lưu

**Ảnh hưởng:** Dài 255 trả 201. Dài 256 trả lỗi 500 nhưng booking vẫn được lưu, khách tưởng thất bại và có thể đặt lại.

```text
> POST /api/booking
> {"roomid":95,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb.ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc.dddddddddddddddddddddddddddddddddddddddddddddddddddddddddd.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":61,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":95},"bookingid":61}

> POST /api/booking
> {"roomid":96,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb.ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc.ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 500 {"timestamp":"2026-12-30T22:00:22.120Z","status":500,"error":"Internal Server Error","path":"/booking/"}
```

Lịch phòng ngay sau đó:

```text
< 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}]}
```

### P3 · 33. Thông báo lỗi lộ tên class và SQL trong mã nguồn

**Ảnh hưởng:** Lộ cấu trúc bên trong cho người ngoài.

```text
> POST /api/booking
> {"roomid":63,"firstname":"ab","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 400 {"error":"BAD_REQUEST","errorCode":400,"errorMessage":"Validation failed for argument [0] in public org.springframework.http.ResponseEntity<com.automationintesting.model.db.CreatedBooking> com.automationintesting.api.BookingController.createBooking(com.automationintesting.model.db.Booking) throws java.sql.SQLException: [Fiel...
```

### P3 · 38. Kiểu dữ liệu gần đúng bị tự đổi

**Ảnh hưởng:** Số phòng lẻ bị bỏ phần thập phân, tên dạng số bị đổi thành chữ, đều được đặt thành công.

```text
> POST /api/booking
> {"roomid":114.5,"firstname":"Mai","lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":71,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":114},"bookingid":71}

> POST /api/booking
> {"roomid":115,"firstname":12345,"lastname":"Trần Thị","depositpaid":false,"email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":72,"depositpaid":false,"firstname":"12345","lastname":"Trần Thị","roomid":115},"bookingid":72}
```

Lịch phòng ngay sau đó:

```text
< 200 {"bookings":[{"bookingDates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}]}
```

### P3 · 41. Tra phòng không tồn tại thì lỗi máy chủ

**Ảnh hưởng:** Phải là 404.

```text
> GET /api/room/999999
< 500 {"timestamp":"2026-12-30T22:02:25.762Z","status":500,"error":"Internal Server Error","path":"/room/999999"}

> GET /api/room/0
< 500 {"timestamp":"2026-12-30T22:02:27.807Z","status":500,"error":"Internal Server Error","path":"/room/0"}
```

### P3 · 46. Số phòng là chữ thì lỗi máy chủ

**Ảnh hưởng:** Dòng thiếu roomid đạt (400). Chỉ dòng roomid=abc fail.

```text
> GET /api/booking/summary?roomid=abc
< 500 {"timestamp":"2026-12-30T22:02:37.404Z","status":500,"error":"Internal Server Error","path":"/booking/summary"}
```

### P3 · 51. Ngày sai dạng thì lỗi máy chủ

**Ảnh hưởng:** Hai dòng thiếu ngày đạt (400). Hai dòng ngày là chữ fail.

```text
> GET /api/booking/unavailable?checkin=abc&checkout=2028-01-15
< 500 {"timestamp":"2026-12-30T22:03:04.638Z","status":500,"error":"Internal Server Error","path":"/booking/unavailable"}

> GET /api/booking/unavailable?checkin=2028-01-10&checkout=abc
< 500 {"timestamp":"2026-12-30T22:03:06.462Z","status":500,"error":"Internal Server Error","path":"/booking/unavailable"}
```

### P3 · 52. Khoảng ngày vô lý vẫn trả 200

**Ảnh hưởng:** Người dùng không được báo là nhập sai ngày.

```text
> GET /api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-10
< 200 []

> GET /api/booking/unavailable?checkin=2028-01-10&checkout=2028-01-09
< 200 []
```

### P3 · 59. SQL injection ở danh sách booking (cần đăng nhập)

**Ảnh hưởng:** Trả booking của mọi phòng thay vì báo lỗi.

```text
> GET /api/booking?roomid=1%20OR%201=1
< 200 (danh sách 7 booking của nhiều phòng, có tên khách, đã lược bỏ)
```

### P3 · 63. Không gửi depositpaid vẫn đặt được

**Ảnh hưởng:** Hệ thống tự coi là chưa đặt cọc. Dòng null đạt (400).

```text
> POST /api/booking
> {"roomid":97,"firstname":"Mai","lastname":"Trần Thị","email":"mai.tran@example.com","phone":"84900000002","bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"}}
< 201 {"booking":{"bookingdates":{"checkin":"2028-01-10","checkout":"2028-01-12"},"bookingid":63,"depositpaid":false,"firstname":"Mai","lastname":"Trần Thị","roomid":97},"bookingid":63}
```

## 6. Ghi chú

- **Khác cột Dự kiến:** không có scenario nào trái dự kiến. Scenario 38 ghi "chưa chắc", kết quả thật là 201 ở cả 2 dòng.
- **Mong đợi theo file Word:** Phụ lục quy định khi hai bên khác nhau thì theo Word. Vì vậy scenario 14 và 42 kiểm 4xx, scenario 19 kiểm 400 hoặc 409, scenario 45 nhận cả 404 lẫn lịch trống, scenario 55 và 58 kiểm 401 hoặc 403.
- **Dòng null của email, phone, depositpaid:** web trả 400 nhưng không nêu trường nào sai. Theo prompt, các dòng này chỉ kiểm status và số booking nên tính là Pass (STT Word 79 và 82).
- **Chạy lại:** scenario 2 và 3 fail ở lượt đầu vì web trả 502 lúc đăng nhập. Chạy lại một lần thì cả hai đều pass.
- **Dữ liệu tạm:** đã dọn hết, không còn phòng hoặc booking nào của test trên web.
