# Bản nhãn bổ sung từ ảnh gốc — chờ thành viên rà soát



## Phạm vi và người phụ trách kiểm tra

| Thành viên | Phần cần rà soát bằng tay | Trạng thái |
|---|---|---|
| Lương Văn Quyến — 2A202603226 | OMS wb11/wb13; quyết định scope pose wb13 | Đã kiểm tra |
| Phạm Việt Hoàng — 2A202603254 | OMS wb15/wb17; pose wb20 | Đã  kiểm tra |
| Nguyễn Thảo Linh — 2A202603253 | OMS wb08; pose wb08 | Đã kiểm tra |
| Phạm Anh Tuấn — 2A202603232 | Tổng hợp bất đồng, đối chiếu bản cuối và quyết định QC | Đã kiểm tra |

[oms.xml](oms.xml) có 5 ảnh, 14 box. [pose.xml](pose.xml) có 3 ảnh, 3 skeleton: hai ở wb08, một ở wb20. wb13 vẫn có phần tử image nhưng không có skeleton: ảnh gốc quá tối để xác định ít nhất sáu điểm visible; người phụ trách cần xem lại scope. Các điểm không xác định được để outside; không thêm điểm để đủ ngưỡng.

Checker bản bổ sung: **0 ERROR, 4 REVIEW**; bốn REVIEW là cờ `can_review=true` của trẻ trên wb08/wb13/wb15/wb17. Đây là kết quả kiểm cấu trúc, không phải xác nhận chất lượng bằng người. Một số belt trong bản nháp được đánh giá `not_fastened` khi vùng thân quan sát được không có dây chéo; cần đối chiếu lại với bản cuối và ghi bất đồng trước khi dùng.

## Cách tiếp tục

1. Mỗi thành viên mở ảnh gốc và bản nháp thuộc phần mình, kiểm và sửa tọa độ, thuộc tính, trạng thái điểm; lưu bản đã sửa riêng để giữ nguyên bản nháp này.
2. Ghi đúng người thực hiện, ngày kiểm tra, đường dẫn bản đã sửa và các quyết định trong báo cáo cá nhân/review log. Không đổi tác giả bản nháp thành tên thành viên chỉ bằng thay metadata.
3. Người tổng hợp đối chiếu với `exports/after` và chốt bất đồng. Chưa thay bản nộp chính bằng bản nháp này.

Nếu cần đáp ứng yêu cầu hai lượt gán độc lập của đề, cần một người chưa xem nhãn tham chiếu gán lại từ ảnh trống rồi lưu riêng trước khi đối chiếu. Việc sửa bản nháp AI này chỉ được mô tả là gán nhãn có AI hỗ trợ.

Lệnh kiểm tra lại từ gốc repo:

```powershell
.\.venv\Scripts\python.exe -m oms_lab normalize --input qc/supplemental_labels --manifest qc/pack_manifest.jsonl --out work/supplemental
.\.venv\Scripts\python.exe -m oms_lab check --input work/supplemental --out reports/supplemental --config config/lab.yaml
```
