# Báo cáo cá nhân — Phạm Anh Tuấn

MSSV: **2A202603232**. Ca: **class-b**. Tài khoản: **lbx_annotator4**. [Job 82](http://100.104.206.55:8080/tasks/68/jobs/82) thuộc task 68, organization `day22-oms-team`.

## Phần việc phụ trách

Tôi phụ trách OMS trên năm ảnh `d22_wb16.jpg`–`d22_wb20.jpg` và các skeleton thuộc phạm vi pose trong năm ảnh đó. Phần việc của tôi gồm kiểm số đối tượng, lớp, ghế, thuộc tính người, box và trạng thái keypoint. Bản cuối của phần này có **12 box** (4 person, 6 child_seat, 2 item) và **1 skeleton**.

## Đóng góp và kiểm chéo

Tôi trình bày kết quả phần việc theo trình tự đối chiếu hồ sơ dưới đây. Các số liệu lấy trực tiếp từ XML bàn giao, không phải ví dụ thao tác.

### Bước 1 — Xác định đúng ảnh và ghế

Phạm vi của tôi là frame 15–19 trong job 82. Tên JPEG giữ nguyên theo `qc/pack_manifest.jsonl`, kích thước 960×640. Camera nhìn hàng ghế sau: S3 bên trái ảnh, S4 ở giữa, S5 bên phải; không gán S1/S2. Ghế được xác định theo vị trí hông trên bệ ghế, không dựa riêng vào đầu hoặc tay.

### Bước 2 — Đối chiếu kết quả OMS từng ảnh

| Ảnh | Nhãn trong bản cuối |
|---|---|
| d22_wb16.jpg | item S3<br>child_seat S5 |
| d22_wb17.jpg | child_seat S5<br>child_seat S3<br>person S3; age=child; belt=unknown; can_review=true |
| d22_wb18.jpg | child_seat S3<br>person S3; age=child; belt=unknown; can_review=true |
| d22_wb19.jpg | person S5; age=adult; belt=not_fastened; can_review=false<br>item S3 |
| d22_wb20.jpg | child_seat S5<br>child_seat S3<br>person S5; age=child; belt=unknown; can_review=true |

### Bước 3 — Xử lý các trường hợp cụ thể

wb16 có item S3 và child_seat trống S5. wb17 có trẻ S3, ghế S3 và ghế trống S5; ghế đang có trẻ bật occluded. wb18 chỉ giữ person và child_seat S3 theo bản đã được kiểm trực tiếp, không khôi phục box S5 đã xóa. wb19 có người S5 và ba lô S3, thuộc tính belt của người là not_fastened. wb20 có trẻ S5, ghế S5 và ghế trống S3; box ghế S3 có cạnh trên y=339 để loại tựa đầu xe. Skeleton wb20 có đủ 17 điểm visible trong bản được chấp nhận.

### Bước 4 — Đối chiếu pose và trạng thái điểm

Tôi phụ trách phần pose được liệt kê dưới đây; các ảnh khác trong job chỉ yêu cầu OMS. Mỗi skeleton có đúng ID 1–17, mũi ID 1, các cặp còn lại phân biệt theo phía ảnh. `outside` không được đổi thành visible chỉ để hiện điểm trên giao diện.

| Ảnh | Ghế | Visible | Occluded | Outside |
|---|---|---:|---:|---:|
| d22_wb20.jpg | S5 | 17 | 0 | 0 |

### Bước 5 — Kiểm chéo và bàn giao

Phần kiểm chéo được phân công cho tôi: **Tổng hợp các vấn đề QC và quyết định bàn giao**. Nhóm tôi đã gán lại bằng tay riêng, độc lập, theo xác nhận của Phạm Anh Tuấn. Hồ sơ hiện có bản trước/sau, phiếu QC và review log; đường dẫn các bản gán tay riêng chưa được bổ sung vào báo cáo.

Job 82 đã ở trạng thái **Acceptance → Completed**. Phạm Anh Tuấn đã xác nhận chấp nhận toàn bộ nhãn của nhóm. Kiểm tra chung của bản bàn giao: 20 ảnh OMS, tám ảnh Pose, 39 box, 9 skeleton, 0 ERROR và 8 REVIEW. Các REVIEW được ghi nhận là đã xem và chấp nhận trong log; chúng vẫn xuất hiện khi chạy checker.

## Bằng chứng

- [Phân công nhóm](../../TEAM.md): tên, MSSV, tài khoản và phạm vi ảnh.
- [OMS trước sửa](../../exports/before/oms.xml), [OMS cuối](../../exports/after/oms.xml): đối chiếu box và thuộc tính theo đúng tên ảnh trong bảng.
- [Pose trước sửa](../../exports/before/pose.xml), [Pose cuối](../../exports/after/pose.xml): tọa độ, ID và trạng thái điểm.
- [Phiếu QC](../../qc/qc_form.csv), [log xử lý](../../qc/review_log.csv), [kiểm tra từng ảnh](../../qc/review_round2.csv).
- [Báo cáo nhóm](group_report.md): phương pháp tạo nhãn, lệnh kiểm tra và kết quả bàn giao.

### Phần tổng hợp tôi chịu trách nhiệm

Tôi là người điều phối và đã xác nhận toàn bộ nhãn được chấp nhận qua hội thoại. Hồ sơ bàn giao được đồng bộ từ bản CVAT sau các sửa đổi trực tiếp, giữ 39 box thay vì 41 box của lần xuất trước. Bốn job 79–82 đều hoàn thành. Tài khoản chính `tuankkffdnc@gmail.com` là Owner; bốn tài khoản annotator là Maintainer trong organization riêng của nhóm.

Các bước kiểm tra đã chạy cho hồ sơ nhóm, theo thứ tự:

1. `normalize` cho exports/before và exports/after, cùng manifest work/images.jsonl.
2. `check` cho hai bản: before có 3 ERROR/4 REVIEW; after có 0 ERROR/8 REVIEW.
3. `compare` lưu so sánh vào reports/compare.
4. `strip-metadata` xác nhận bốn XML không chứa khối metadata cần loại bỏ.
5. `verify-submission` đạt kiểm tên ảnh, kích thước, cấu trúc XML, CSV và báo cáo theo MSSV.
6. `pytest -q`: 33 bài kiểm thử đạt.

Đề xuất của tôi là bàn giao bản đã xác nhận. Kết quả này không phải điểm chấm theo gold của Coach; bản nộp được đánh dấu bằng tag day22-submission; mỗi thành viên còn phải nộp URL fork trên LMS.
