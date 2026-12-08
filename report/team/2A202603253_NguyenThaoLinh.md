# Báo cáo cá nhân — Nguyễn Thảo Linh

MSSV: **2A202603253**. Ca: **class-b**. Tài khoản: **lbx_annotator3**. [Job 81](http://100.104.206.55:8080/tasks/68/jobs/81) thuộc task 68, organization `day22-oms-team`.

## Phần việc phụ trách

Tôi phụ trách OMS trên năm ảnh `d22_wb11.jpg`–`d22_wb15.jpg` và các skeleton thuộc phạm vi pose trong năm ảnh đó. Phần việc của tôi gồm kiểm số đối tượng, lớp, ghế, thuộc tính người, box và trạng thái keypoint. Bản cuối của phần này có **11 box** (7 person, 2 child_seat, 2 item) và **0 skeleton**.

## Đóng góp và kiểm chéo

Tôi trình bày kết quả phần việc theo trình tự đối chiếu hồ sơ dưới đây. Các số liệu lấy trực tiếp từ XML bàn giao, không phải ví dụ thao tác.

### Bước 1 — Xác định đúng ảnh và ghế

Phạm vi của tôi là frame 10–14 trong job 81. Tên JPEG giữ nguyên theo `qc/pack_manifest.jsonl`, kích thước 960×640. Camera nhìn hàng ghế sau: S3 bên trái ảnh, S4 ở giữa, S5 bên phải; không gán S1/S2. Ghế được xác định theo vị trí hông trên bệ ghế, không dựa riêng vào đầu hoặc tay.

### Bước 2 — Đối chiếu kết quả OMS từng ảnh

| Ảnh | Nhãn trong bản cuối |
|---|---|
| d22_wb11.jpg | person S3; age=adult; belt=not_fastened; can_review=false<br>person S5; age=adult; belt=not_fastened; can_review=false |
| d22_wb12.jpg | person S3; age=adult; belt=not_fastened; can_review=false<br>item S5 |
| d22_wb13.jpg | item S5<br>person S3; age=child; belt=unknown; can_review=true<br>child_seat S3 |
| d22_wb14.jpg | person S3; age=adult; belt=not_fastened; can_review=false |
| d22_wb15.jpg | child_seat S5<br>person S5; age=child; belt=not_fastened; can_review=true<br>person S3; age=adult; belt=not_fastened; can_review=false |

### Bước 3 — Xử lý các trường hợp cụ thể

wb11 sửa mã S1 trong prelabel thành S3, người còn lại ở S5. wb12 bổ sung belt=not_fastened cho người S3 và giữ item S5. wb14 chỉ giữ một person S3, xử lý cảnh báo trùng ghế do box thừa. wb15 có người lớn S3, trẻ S5 và child_seat S5; bản cuối hai person đều belt=not_fastened. wb13 giữ trẻ và ghế ở S3, thùng carton ở S5. Skeleton không đủ điều kiện scope đã được loại khỏi bản cuối: ảnh tối và bị che, không xác định được ít nhất sáu điểm visible. Ảnh wb13 vẫn có trong XML pose, không còn skeleton; box OMS không bị xóa.

### Bước 4 — Đối chiếu pose và trạng thái điểm

Tôi phụ trách phần pose được liệt kê dưới đây; các ảnh khác trong job chỉ yêu cầu OMS. Mỗi skeleton có đúng ID 1–17, mũi ID 1, các cặp còn lại phân biệt theo phía ảnh. `outside` không được đổi thành visible chỉ để hiện điểm trên giao diện.

| Ảnh | Ghế | Visible | Occluded | Outside |
|---|---|---:|---:|---:|
| d22_wb13.jpg | S3 | — | — | — |

### Bước 5 — Kiểm chéo và bàn giao

Phần kiểm chéo được phân công cho tôi: **OMS wb08; pose wb08**. Nhóm tôi đã gán lại bằng tay riêng, độc lập, theo xác nhận của Phạm Anh Tuấn. Hồ sơ hiện có bản trước/sau, phiếu QC và review log; đường dẫn các bản gán tay riêng chưa được bổ sung vào báo cáo.

Job 81 đã ở trạng thái **Acceptance → Completed**. Phạm Anh Tuấn đã xác nhận chấp nhận toàn bộ nhãn của nhóm. Kiểm tra chung của bản bàn giao: 20 ảnh OMS, tám ảnh Pose, 39 box, 9 skeleton, 0 ERROR và 8 REVIEW. Các REVIEW được ghi nhận là đã xem và chấp nhận trong log; chúng vẫn xuất hiện khi chạy checker.

## Bằng chứng

- [Phân công nhóm](../../TEAM.md): tên, MSSV, tài khoản và phạm vi ảnh.
- [OMS trước sửa](../../exports/before/oms.xml), [OMS cuối](../../exports/after/oms.xml): đối chiếu box và thuộc tính theo đúng tên ảnh trong bảng.
- [Pose trước sửa](../../exports/before/pose.xml), [Pose cuối](../../exports/after/pose.xml): tọa độ, ID và trạng thái điểm.
- [Phiếu QC](../../qc/qc_form.csv), [log xử lý](../../qc/review_log.csv), [kiểm tra từng ảnh](../../qc/review_round2.csv).
- [Báo cáo nhóm](group_report.md): phương pháp tạo nhãn, lệnh kiểm tra và kết quả bàn giao.

### Quyết định kiểm duyệt wb13 — bản cuối

Skeleton S3 của wb13 trước đây có 0 visible, 9 occluded, 8 outside. Sau khi xem lại JPEG gốc và bản tăng sáng, không đủ căn cứ xác định sáu điểm visible; các mốc đầu của skeleton cũ cũng không đủ chắc chắn. Theo tiêu chí scope tại docs/GUIDELINE.md, skeleton 96223 đã được loại khỏi Job 81 và XML pose cuối. Box trẻ S3, ghế S3 và item S5 giữ nguyên. Ảnh wb13 vẫn có trong XML pose gồm tám ảnh. Đây là quyết định loại skeleton không đủ điều kiện, không phải bổ sung sáu điểm cho đủ ngưỡng.
