# Báo cáo cá nhân — Lương Văn Quyến

MSSV: **2A202603226**. Ca: **class-b**. Tài khoản: **lbx_annotator1**. [Job 79](http://100.104.206.55:8080/tasks/68/jobs/79) thuộc task 68, organization `day22-oms-team`.

## Phần việc phụ trách

Tôi phụ trách OMS trên năm ảnh `d22_wb01.jpg`–`d22_wb05.jpg` và các skeleton thuộc phạm vi pose trong năm ảnh đó. Phần việc của tôi gồm kiểm số đối tượng, lớp, ghế, thuộc tính người, box và trạng thái keypoint. Bản cuối của phần này có **8 box** (6 person, 2 child_seat, 0 item) và **5 skeleton**.

## Đóng góp và kiểm chéo

Tôi trình bày kết quả phần việc theo trình tự đối chiếu hồ sơ dưới đây. Các số liệu lấy trực tiếp từ XML bàn giao, không phải ví dụ thao tác.

### Bước 1 — Xác định đúng ảnh và ghế

Phạm vi của tôi là frame 0–4 trong job 79. Tên JPEG giữ nguyên theo `qc/pack_manifest.jsonl`, kích thước 960×640. Camera nhìn hàng ghế sau: S3 bên trái ảnh, S4 ở giữa, S5 bên phải; không gán S1/S2. Ghế được xác định theo vị trí hông trên bệ ghế, không dựa riêng vào đầu hoặc tay.

### Bước 2 — Đối chiếu kết quả OMS từng ảnh

| Ảnh | Nhãn trong bản cuối |
|---|---|
| d22_wb01.jpg | person S3; age=adult; belt=unknown; can_review=false |
| d22_wb02.jpg | person S5; age=adult; belt=unknown; can_review=false |
| d22_wb03.jpg | person S5; age=adult; belt=not_fastened; can_review=false<br>person S3; age=adult; belt=not_fastened; can_review=false |
| d22_wb04.jpg | person S3; age=child; belt=unknown; can_review=true<br>child_seat S3 |
| d22_wb05.jpg | person S3; age=child; belt=unknown; can_review=true<br>child_seat S3 |

### Bước 3 — Xử lý các trường hợp cụ thể

Ở wb01, ảnh tối nên belt giữ unknown. Điểm tai phải ảnh từng nằm trên tóc được đặt outside. Ở wb03, box người S3 được mở rộng cạnh phải tới x=545 để chứa cánh tay; cổ tay phải ảnh không xác định được do người bên cạnh che nên đặt outside. wb04/wb05 có trẻ trong ghế, age=child và can_review=true. wb05 có thanh ghế che vùng mặt nên năm mốc đầu không được ghi visible.

### Bước 4 — Đối chiếu pose và trạng thái điểm

Tôi phụ trách phần pose được liệt kê dưới đây; các ảnh khác trong job chỉ yêu cầu OMS. Mỗi skeleton có đúng ID 1–17, mũi ID 1, các cặp còn lại phân biệt theo phía ảnh. `outside` không được đổi thành visible chỉ để hiện điểm trên giao diện.

| Ảnh | Ghế | Visible | Occluded | Outside |
|---|---|---:|---:|---:|
| d22_wb01.jpg | S3 | 6 | 6 | 5 |
| d22_wb03.jpg | S5 | 13 | 2 | 2 |
| d22_wb03.jpg | S3 | 14 | 0 | 3 |
| d22_wb04.jpg | S3 | 16 | 0 | 1 |
| d22_wb05.jpg | S3 | 11 | 6 | 0 |

### Bước 5 — Kiểm chéo và bàn giao

Phần kiểm chéo được phân công cho tôi: **OMS wb11/wb13; pose wb13**. Nhóm tôi đã gán lại bằng tay riêng, độc lập, theo xác nhận của Phạm Anh Tuấn. Hồ sơ hiện có bản trước/sau, phiếu QC và review log; đường dẫn các bản gán tay riêng chưa được bổ sung vào báo cáo.

Job 79 đã ở trạng thái **Acceptance → Completed**. Phạm Anh Tuấn đã xác nhận chấp nhận toàn bộ nhãn của nhóm. Kiểm tra chung của bản bàn giao: 20 ảnh OMS, tám ảnh Pose, 39 box, 9 skeleton, 0 ERROR và 8 REVIEW. Các REVIEW được ghi nhận là đã xem và chấp nhận trong log; chúng vẫn xuất hiện khi chạy checker.

## Bằng chứng

- [Phân công nhóm](../../TEAM.md): tên, MSSV, tài khoản và phạm vi ảnh.
- [OMS trước sửa](../../exports/before/oms.xml), [OMS cuối](../../exports/after/oms.xml): đối chiếu box và thuộc tính theo đúng tên ảnh trong bảng.
- [Pose trước sửa](../../exports/before/pose.xml), [Pose cuối](../../exports/after/pose.xml): tọa độ, ID và trạng thái điểm.
- [Phiếu QC](../../qc/qc_form.csv), [log xử lý](../../qc/review_log.csv), [kiểm tra từng ảnh](../../qc/review_round2.csv).
- [Báo cáo nhóm](group_report.md): phương pháp tạo nhãn, lệnh kiểm tra và kết quả bàn giao.

### Quyết định kiểm duyệt wb13 — bản cuối

Skeleton S3 của wb13 trước đây có 0 visible, 9 occluded, 8 outside. Sau khi xem lại JPEG gốc và bản tăng sáng, không đủ căn cứ xác định sáu điểm visible; các mốc đầu của skeleton cũ cũng không đủ chắc chắn. Theo tiêu chí scope tại docs/GUIDELINE.md, skeleton 96223 đã được loại khỏi Job 81 và XML pose cuối. Box trẻ S3, ghế S3 và item S5 giữ nguyên. Ảnh wb13 vẫn có trong XML pose gồm tám ảnh. Đây là quyết định loại skeleton không đủ điều kiện, không phải bổ sung sáu điểm cho đủ ngưỡng. Các mô tả 0/9/8 phía trên là trạng thái trước quyết định này.
