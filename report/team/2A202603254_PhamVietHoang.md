# Báo cáo cá nhân — Phạm Việt Hoàng

MSSV: **2A202603254**. Ca: **class-b**. Tài khoản: **lbx_annotator2**. [Job 80](http://100.104.206.55:8080/tasks/68/jobs/80) thuộc task 68, organization `day22-oms-team`.

## Phần việc phụ trách

Tôi phụ trách OMS trên năm ảnh `d22_wb06.jpg`–`d22_wb10.jpg` và các skeleton thuộc phạm vi pose trong năm ảnh đó. Phần việc của tôi gồm kiểm số đối tượng, lớp, ghế, thuộc tính người, box và trạng thái keypoint. Bản cuối của phần này có **8 box** (3 person, 4 child_seat, 1 item) và **3 skeleton**.

## Đóng góp và kiểm chéo

Tôi trình bày kết quả phần việc theo trình tự đối chiếu hồ sơ dưới đây. Các số liệu lấy trực tiếp từ XML bàn giao, không phải ví dụ thao tác.

### Bước 1 — Xác định đúng ảnh và ghế

Phạm vi của tôi là frame 5–9 trong job 80. Tên JPEG giữ nguyên theo `qc/pack_manifest.jsonl`, kích thước 960×640. Camera nhìn hàng ghế sau: S3 bên trái ảnh, S4 ở giữa, S5 bên phải; không gán S1/S2. Ghế được xác định theo vị trí hông trên bệ ghế, không dựa riêng vào đầu hoặc tay.

### Bước 2 — Đối chiếu kết quả OMS từng ảnh

| Ảnh | Nhãn trong bản cuối |
|---|---|
| d22_wb06.jpg | child_seat S3 |
| d22_wb07.jpg | child_seat S3 |
| d22_wb08.jpg | child_seat S3<br>person S5; age=adult; belt=not_fastened; can_review=false<br>person S3; age=child; belt=unknown; can_review=true |
| d22_wb09.jpg | person S5; age=adult; belt=not_fastened; can_review=false<br>child_seat S3 |
| d22_wb10.jpg | item S3 |

### Bước 3 — Xử lý các trường hợp cụ thể

wb06/wb07 có ghế trẻ trống S3: mỗi ảnh vẫn giữ một child_seat, không thêm person. wb08 có hai người, trẻ S3 và người lớn S5; cạnh trên box ghế S3 được chỉnh tới y=213 để không bao tựa đầu cố định của xe. wb09 có người S5 và ghế trống S3. Bản cuối wb10 chỉ giữ một item S3; box item S5 đã được bỏ trong quá trình kiểm trực tiếp và không xuất hiện trong XML bàn giao.

### Bước 4 — Đối chiếu pose và trạng thái điểm

Tôi phụ trách phần pose được liệt kê dưới đây; các ảnh khác trong job chỉ yêu cầu OMS. Mỗi skeleton có đúng ID 1–17, mũi ID 1, các cặp còn lại phân biệt theo phía ảnh. `outside` không được đổi thành visible chỉ để hiện điểm trên giao diện.

| Ảnh | Ghế | Visible | Occluded | Outside |
|---|---|---:|---:|---:|
| d22_wb08.jpg | S5 | 15 | 0 | 2 |
| d22_wb08.jpg | S3 | 16 | 1 | 0 |
| d22_wb09.jpg | S5 | 13 | 1 | 3 |

### Bước 5 — Kiểm chéo và bàn giao

Phần kiểm chéo được phân công cho tôi: **OMS wb15/wb17; pose wb20**. Nhóm tôi đã gán lại bằng tay riêng, độc lập, theo xác nhận của Phạm Anh Tuấn. Hồ sơ hiện có bản trước/sau, phiếu QC và review log; đường dẫn các bản gán tay riêng chưa được bổ sung vào báo cáo.

Job 80 đã ở trạng thái **Acceptance → Completed**. Phạm Anh Tuấn đã xác nhận chấp nhận toàn bộ nhãn của nhóm. Kiểm tra chung của bản bàn giao: 20 ảnh OMS, tám ảnh Pose, 39 box, 9 skeleton, 0 ERROR và 8 REVIEW. Các REVIEW được ghi nhận là đã xem và chấp nhận trong log; chúng vẫn xuất hiện khi chạy checker.

## Bằng chứng

- [Phân công nhóm](../../TEAM.md): tên, MSSV, tài khoản và phạm vi ảnh.
- [OMS trước sửa](../../exports/before/oms.xml), [OMS cuối](../../exports/after/oms.xml): đối chiếu box và thuộc tính theo đúng tên ảnh trong bảng.
- [Pose trước sửa](../../exports/before/pose.xml), [Pose cuối](../../exports/after/pose.xml): tọa độ, ID và trạng thái điểm.
- [Phiếu QC](../../qc/qc_form.csv), [log xử lý](../../qc/review_log.csv), [kiểm tra từng ảnh](../../qc/review_round2.csv).
- [Báo cáo nhóm](group_report.md): phương pháp tạo nhãn, lệnh kiểm tra và kết quả bàn giao.
