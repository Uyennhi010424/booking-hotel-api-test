# Test API đặt phòng khách sạn

Bộ test tự động gọi API của https://automationintesting.online và kiểm tra hệ thống trả lời đúng hay sai. Kịch bản viết bằng tiếng Việt, dùng công cụ Gauge.

## Chuẩn bị một lần

1. Cài JDK 11 trở lên, Maven và Gauge.
2. Cài plugin Java cho Gauge: `gauge install java`
3. Tạo file `env/default/admin.properties` với nội dung dưới đây. Đây là tài khoản demo công khai của web, file này không đưa lên git.

```
adminUsername = <tên đăng nhập>
adminPassword = <mật khẩu>
```

## Cách chạy

Mở PowerShell tại thư mục dự án (thư mục có file `pom.xml`), rồi gõ một trong các lệnh sau:

| Muốn chạy                 | Lệnh                                                       |
| ------------------------- | ---------------------------------------------------------- |
| Tất cả                    | `mvn test`                                                 |
| Một file                  | `mvn test "-DspecsDir=specs/tao_booking_thanh_cong.spec"`  |
| Một scenario theo số STT  | `mvn test "-Dtags=STT-02"`                                 |
| Nhóm kiểm tra nhanh       | `mvn test "-Dtags=smoke"`                                  |
| Nhóm quan trọng nhất      | `mvn test "-Dtags=P0"`                                     |
| Bỏ qua lỗi đã biết        | `mvn test "-Dtags=!loi-he-thong"`                          |
| Chỉ các lỗi đã biết       | `mvn test "-Dtags=loi-he-thong"`                           |

VS Code gạch đỏ một câu với lỗi "Step implementation not found" dù câu đó đã có trong code: mở file `src/test/java/ApiStep.java` một lần là hết.

Không gõ `gauge run` trực tiếp, vì Gauge sẽ không thấy phần code Java. Mỗi lúc chỉ chạy một lệnh, vì web dùng chung với nhiều người.

Nếu tiếng Việt hiện sai trong cửa sổ lệnh, gõ `chcp 65001` rồi chạy lại.

## Cách đọc kết quả

Chạy xong, terminal in ra dòng này (nằm phía trên phần tổng kết). Giữ Ctrl và bấm vào link để xem trang kết quả trên trình duyệt:

```
>>> XEM KẾT QUẢ (Ctrl + bấm chuột): http://localhost:8899/
```

Muốn trình duyệt tự mở báo cáo khi chạy xong, thêm `; start http://localhost:8899/` vào cuối lệnh, ví dụ:

```
mvn test; start http://localhost:8899/
```

Link chỉ mở được trên máy vừa chạy test, dùng trong 8 giờ và mất khi đóng terminal. Lúc đó chạy lại test hoặc mở file `reports/html-report/index.html`.

Phần tổng kết trong terminal trông như sau:

```
Scenarios: 14 executed  12 passed  2 failed  0 skipped
```

- `passed`: hệ thống làm đúng mong đợi.
- `failed`: hệ thống làm khác mong đợi. Dòng `expected` là kết quả đúng, dòng `but was` là kết quả thật.
- `BUILD FAILURE` nghĩa là có ít nhất một scenario fail, không có nghĩa là bộ test bị hỏng.
- Tag `loi-he-thong` đánh dấu 20 scenario đang fail do lỗi thật của web. Bỏ qua nhóm này thì phải ra `BUILD SUCCESS`. Nếu không, scenario fail là lỗi mới, cần xem lại.
- Web tự khôi phục dữ liệu khoảng 10 phút một lần, có thể làm một scenario fail oan. Vì vậy scenario nào fail mà không mang tag `loi-he-thong` sẽ được tự chạy lại một lần. Nếu web tạm sập (lỗi 502) lúc đăng nhập, test tự chờ tối đa 1 phút.
- Khi web đã sửa lỗi nào thì gỡ tag đó khỏi scenario tương ứng.

Một số scenario fail vì hệ thống có lỗi thật. Danh sách nằm trong [KET_QUA.md](KET_QUA.md), gồm hai bảng: theo 65 scenario và theo 134 STT của file Word.

Toàn bộ request và response của các lần chạy nằm trong `logs/api-evidence.log`, lần mới nhất ở cuối file.

## Cách đọc một scenario

```
## 2. Khi phòng chưa có booking nào
* kiểm tra phòng "${:SC_roomId}" có đúng "0" booking
* đặt phòng "${:SC_roomId}" từ "ngày 10" đến "ngày 12" cho khách chuẩn
```

### Bố cục của file

| Trong file             | Nghĩa                                          |
| ---------------------- | ---------------------------------------------- |
| Các bước ở đầu file    | Chuẩn bị, chạy **trước** mỗi scenario          |
| Dòng bắt đầu bằng `##` | Tên scenario                                   |
| Bảng dưới tên scenario | Mỗi dòng là một lần chạy với dữ liệu khác nhau |
| Dòng bắt đầu bằng `*`  | Một bước, chạy từ trên xuống                   |
| Các bước dưới `___`    | Dọn dữ liệu, chạy **sau** mỗi scenario         |

### Ký hiệu trong câu

| Ký hiệu           | Nghĩa                                                 |
| ----------------- | ----------------------------------------------------- |
| `ngày 10`         | Hôm nay cộng 10 ngày và 1 năm                         |
| `<checkIn>`       | Giá trị lấy từ cột `checkIn` của bảng                 |
| `"${:SC_roomId}"` | Mã phòng tạm vừa tạo, đã lưu lại để dùng tiếp         |
| `__SKIP__`        | Không gửi giá trị này; ở cột `lyDo` là không kiểm     |
| `__NULL__`        | Gửi giá trị null                                      |
| `{18 chữ a}`      | Chữ a lặp lại 18 lần                                  |
| `{3 dấu cách}`    | Ba dấu cách                                           |
| Khách chuẩn       | Khách Trần Thị Mai, thông tin hợp lệ                  |
| Booking A         | Booking tạo trước ở phòng tạm, từ ngày 10 đến ngày 15 |

## Các thư mục

```
API_auto_test/
├── specs/                        Kịch bản: kiểm tra điều gì
├── concept/                      Các câu dùng chung: mỗi câu gồm những bước nào
├── src/test/java/ApiStep.java    Code gọi API và so sánh kết quả
├── src/test/java/ReportLink.java Hiện link xem kết quả sau khi chạy
├── env/default/                  Địa chỉ web và cấu hình
├── logs/api-evidence.log         Request và response của các lần chạy
└── KET_QUA.md                    Kết quả và các lỗi đã tìm thấy
```

Test tự tạo phòng tạm và tự xóa. Phòng 1, 2, 3 có sẵn trên web không bị sửa.
