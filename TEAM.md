# Nhóm Day 22 OMS

## Thông tin nhóm

- Tên nhóm: LuongVanQuyen
- Level và ca: L23 theo tên fork hiện tại; ca chiều (class-b). Level chính thức cần đối chiếu LMS.
- Mã gói đề: class-b-student, 20 ảnh d22_wb01.jpg–d22_wb20.jpg
- URL fork: https://github.com/VanQuyen11/K5-L23-Day22-LuongVanQuyen-2A202603226-OMS
- Điều phối và tổng hợp: Phạm Anh Tuấn — 2A202603232
- Tổ chức CVAT theo yêu cầu nhóm: [task 68](http://100.104.206.55:8080/tasks/68) chung, bốn job, mỗi job năm ảnh; Quyến dùng job 79, Hoàng job 80, Linh job 81, Tuấn job 82. Đã xác minh từng tài khoản đăng nhập và đọc được job được giao.
- Điều chỉnh so với đề: gộp OMS và Pose vào một task theo yêu cầu nhóm. Nhãn skeleton trong CVAT là `person_pose` để phân biệt với box `person`; bản xuất đã tách riêng 20 ảnh OMS và 8 ảnh Pose, đổi nhãn skeleton về `person`.

## Thành viên

| STT | Họ tên | MSSV | Vai trò và phần việc |
|---:|---|---|---|
| 1 | Lương Văn Quyến | 2A202603226 | lbx_annotator1; OMS wb01–wb05, pose wb01/wb03/wb04/wb05; kiểm chéo độc lập OMS wb11/wb13 và pose wb13. |
| 2 | Phạm Việt Hoàng | 2A202603254 | lbx_annotator2; OMS wb06–wb10, pose wb08/wb09; kiểm chéo độc lập OMS wb15/wb17 và pose wb20. |
| 3 | Nguyễn Thảo Linh | 2A202603253 | lbx_annotator3; sửa OMS wb11–wb15, pose wb13; kiểm chéo độc lập OMS wb08 và pose wb08. |
| 4 | Phạm Anh Tuấn | 2A202603232 | lbx_annotator4; sửa OMS wb16–wb20, pose wb20; điều phối công cụ, tổng hợp XML trước/sau, QC 4, review log, checker và báo cáo nhóm. |

Nhóm có 4 thành viên: Lương Văn Quyến, Phạm Việt Hoàng, Nguyễn Thảo Linh và Phạm Anh Tuấn. Báo cáo: [Quyến](report/team/2A202603226_LuongVanQuyen.md), [Hoàng](report/team/2A202603254_PhamVietHoang.md), [Linh](report/team/2A202603253_NguyenThaoLinh.md), [Tuấn](report/team/2A202603232_PhamAnhTuan.md).

Phạm Anh Tuấn xác nhận nhóm đã gán lại bằng tay riêng, độc lập. SAM3/Sapiens được dùng để hỗ trợ tạo nhãn ban đầu. Đường dẫn các bản gán tay riêng chưa được bổ sung vào hồ sơ. Mật khẩu không lưu trong repo.

Trạng thái bàn giao: Phạm Anh Tuấn đã xác nhận chấp nhận toàn bộ nhãn qua hội thoại; job 79–82 Acceptance → Completed. Tài khoản chính tuankkffdnc@gmail.com là Owner; bốn tài khoản lbx_annotator1–4 là Maintainer trong day22-oms-team. Nhóm có bốn thành viên và năm tài khoản truy cập; tài khoản chính là tài khoản bổ sung, không phải thành viên thứ năm.
