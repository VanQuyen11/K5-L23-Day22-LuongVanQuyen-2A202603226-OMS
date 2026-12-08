# Báo cáo nhóm Day 22 OMS

Người tổng hợp: **Phạm Anh Tuấn — 2A202603232**. Tôi tổng hợp kết quả của nhóm từ bản nhãn CVAT đã được chấp nhận và các tệp XML bàn giao.

## Seat map và bộ dữ liệu

Nhóm sử dụng gói **class-b-student**, ca chiều, gồm 20 ảnh `d22_wb01.jpg`–`d22_wb20.jpg`, mỗi ảnh 960×640. Dữ liệu SVIRO/DFKI có giấy phép CC BY-NC-SA 4.0. Danh sách ảnh được lưu trong [manifest](../../qc/pack_manifest.jsonl).

Camera nhìn hàng ghế sau: S3 bên trái ảnh, S4 ở giữa, S5 bên phải. Bản cuối không dùng S1/S2. Tám ảnh yêu cầu pose là wb01, wb03, wb04, wb05, wb08, wb09, wb13 và wb20.

## Before/after và ca khó

### Bước 1 — Tạo bản nhãn ban đầu

Quy trình đã chạy SAM3 cho 20 ảnh với confidence 0.25, NMS 0.5 và các prompt `person`, `child car seat`, `bag`, `backpack`, `suitcase`, `cardboard box`. Sapiens-1B COCO17 chạy trên vùng người trong tám ảnh yêu cầu pose. Các model đặt tại `E:/VIN/seg`, chạy bằng Docker trên RTX 4060 8 GB qua `src/auto_prelabel.py`.

Bản before OMS gồm kết quả detection của wb01–wb10 và prelabel gốc của wb11–wb20; pose before là kết quả Sapiens ban đầu. Thuộc tính seat, age và belt được bổ sung trong bước rà soát, không phải đầu ra của hai model này. Việc chạy công cụ và chuẩn bị hồ sơ có hỗ trợ của Codex/OpenCode; báo cáo cá nhân mô tả trách nhiệm và kết quả theo ảnh, không dùng lịch sử công cụ để xác nhận thao tác riêng của thành viên.

### Bước 2 — Đối chiếu và sửa nhãn OMS

| Phạm vi | Kết quả cụ thể trong bản bàn giao |
|---|---|
| wb01–wb05 | wb01/wb02 giữ belt=unknown. wb03 có hai người S3/S5; cạnh phải box người S3 là x=545. wb04/wb05 có trẻ và ghế S3, age=child, can_review=true. |
| wb06–wb10 | wb06/wb07 chỉ có ghế trẻ trống S3. wb08 có trẻ S3, ghế S3 và người lớn S5. wb09 có người lớn S5 và ghế trống S3. wb10 chỉ giữ một item S3 theo bản cuối trên CVAT. |
| wb11–wb15 | wb11 sửa seat S1 thành S3; wb12 bổ sung belt; wb14 bỏ người trùng. wb13 giữ trẻ và ghế S3, item S5. wb15 giữ belt=not_fastened cho cả hai người theo chỉnh sửa trực tiếp đã được chấp nhận. |
| wb16–wb20 | wb16 có item S3 và ghế S5. wb17 có trẻ S3 và hai ghế. wb18 giữ trẻ/ghế S3, không khôi phục box S5 đã xóa. wb19 bổ sung belt=not_fastened. wb20 giữ hai ghế và trẻ S5; cạnh trên ghế S3 là y=339. |

### Bước 3 — Đối chiếu pose

Mỗi skeleton có 17 điểm, ID 1 là mũi; các cặp điểm dùng phía ảnh theo quy ước đề. Điểm không xác định giữ outside; điểm bị che nhưng xác định được giữ occluded. Ở wb01, điểm tai nằm trên tóc được chuyển outside. Ở wb03, cổ tay bị che không xác định được giữ outside. Ở wb05, năm mốc đầu bị thanh ghế che không được ghi visible.

wb13 đã loại skeleton S3 không đủ điều kiện scope sau khi kiểm JPEG gốc và bản tăng sáng: không xác định được sáu điểm visible, các mốc đầu cũ thiếu căn cứ. Bản cũ có 0 visible, 9 occluded, 8 outside; lần thử Sapiens trên ảnh xoay 180° chỉ có hai điểm đạt confidence 0.5. Skeleton 96223 đã được bỏ khỏi Job 81; giữ nguyên box trẻ, ghế S3 và item S5. Ảnh wb13 vẫn nằm trong tám ảnh của XML pose. Quyết định dựa trên mục Pose 17 của [guideline](../../docs/GUIDELINE.md). wb20 có một skeleton S5 với 17 điểm visible trong bản cuối.

### Bước 4 — Đồng bộ bản được chấp nhận

Tôi đã xác nhận chấp nhận toàn bộ nhãn qua hội thoại. Hồ sơ cuối được đồng bộ từ CVAT sau các chỉnh sửa trực tiếp, giữ việc xóa item S5 ở wb10 và child_seat S5 ở wb18. Các nhãn hiện có source=manual theo yêu cầu; trường source không thay đổi nguồn gốc tạo nhãn ban đầu bằng model.

| Bản | Ảnh OMS | Box | Ảnh pose | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|---:|
| Before | 20 | 36 | 8 | 11 | 3 | 4 |
| After | 20 | 39 | 8 | 9 | 0 | 8 |

Bản after gồm **20 person, 14 child_seat, 5 item** và 153 phần tử keypoint. Bốn tệp bàn giao là [OMS before](../../exports/before/oms.xml), [pose before](../../exports/before/pose.xml), [OMS after](../../exports/after/oms.xml), [pose after](../../exports/after/pose.xml). XML được chuyển từ dữ liệu CVAT sang định dạng bài nộp, tách OMS/pose và đổi skeleton `person_pose` về `person`.

## QC và quyết định bàn giao

Quyết định của tôi: **Release theo xác nhận chấp nhận nhãn**. Bốn job 79–82 đã ở Acceptance → Completed. [Phiếu QC](../../qc/qc_form.csv) có tám câu trả lời yes theo xác nhận đó; [review log](../../qc/review_log.csv) lưu lý do chấp nhận các mục còn lại. [Bảng rà từng ảnh](../../qc/review_round2.csv) lưu lần rà soát trước bản đồng bộ cuối, vì vậy số box cuối lấy theo XML after.

Checker còn **8 REVIEW**: tám `R_PENDING` liên quan cờ kiểm tra trẻ. Các mục được chấp nhận vẫn xuất hiện khi chạy checker; không ghi thành lỗi đã được sửa hết. Không có gold của Coach để kết luận độ chính xác tọa độ.

Tôi xác nhận nhóm đã gán lại bằng tay riêng, độc lập. Phân công kiểm chéo được ghi trong TEAM và báo cáo cá nhân. Đường dẫn các bản gán tay riêng chưa được bổ sung; hai thư mục before/after đang có vẫn thể hiện các phiên bản xử lý đã mô tả ở trên.

## Phân công và lệnh chạy lại

### Bước 5 — Chia phạm vi và tổng hợp kết quả

Nhóm dùng [task 68](http://100.104.206.55:8080/tasks/68), organization `day22-oms-team`, có bốn job, mỗi job năm ảnh. Đây là cách tổ chức một task chung theo yêu cầu của nhóm; bài nộp vẫn tách bốn XML OMS/pose.

| Thành viên | MSSV | Job | Ảnh OMS | Box cuối | Skeleton cuối |
|---|---|---:|---|---:|---:|
| Lương Văn Quyến | 2A202603226 | 79 | wb01–wb05 | 8 | 5 |
| Phạm Việt Hoàng | 2A202603254 | 80 | wb06–wb10 | 8 | 3 |
| Nguyễn Thảo Linh | 2A202603253 | 81 | wb11–wb15 | 11 | 0 |
| Phạm Anh Tuấn | 2A202603232 | 82 | wb16–wb20 | 12 | 1 |

Tài khoản chính `tuankkffdnc@gmail.com` là Owner. Bốn tài khoản `lbx_annotator1`–`lbx_annotator4` lần lượt ứng với bốn thành viên, có vai trò Maintainer và đã được kiểm quyền truy cập task cùng cả bốn job. Nhóm có bốn thành viên đúng danh sách trên và năm tài khoản truy cập. Tài khoản chính là tài khoản bổ sung, không phải thành viên thứ năm. Phân công chi tiết nằm trong [TEAM](../../TEAM.md).

### Bước 6 — Kiểm tra hồ sơ bàn giao

Các lệnh đã chạy từ thư mục gốc repo với môi trường `.venv`:

```text
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m pytest -q
```

Normalize tạo dữ liệu chuẩn hóa để checker đọc; check tạo kết quả 3 ERROR/4 REVIEW ở before và 0 ERROR/8 REVIEW ở after; compare lưu đối chiếu trong `reports/compare`. Bốn XML không còn khối metadata. Verify-submission đạt kiểm tra cấu trúc hồ sơ; 33 kiểm thử đạt. Khi chạy pytest trên máy lab, TMP/TEMP được đặt về `E:/VIN/Labs/D22/oms-pack-8cef5f5f` để tránh lỗi quyền thư mục tạm mặc định.

### Kiểm tra lại trên máy hiện tại — 08/12/2026

Codex đã tạo môi trường `.venv`, cài dependency từ `requirements.txt` và chạy lại kiểm tra trên các XML hiện có. `verify-submission` đạt kiểm tra cấu trúc và schema bản cuối. Normalize dùng `qc/pack_manifest.jsonl` vì bản clone hiện tại chưa có `work/images.jsonl`. Kết quả before là 36 box, 11 skeleton, 3 ERROR và 4 REVIEW; after là 39 box, 9 skeleton, 0 ERROR và 8 REVIEW. Kết quả được tạo tại `reports/before`, `reports/after` và `reports/compare` trên máy, thuộc phạm vi Git ignore.

Bộ kiểm thử chạy bằng `.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider`: **33/33 test đạt**.

Preflight đạt. Sau lần kiểm tra tự động, đã bổ sung đủ 20 JPEG bài làm từ `class-b-student.zip` do người dùng cung cấp; manifest trong ZIP khớp `qc/pack_manifest.jsonl`. Ảnh giữ cục bộ theo Git ignore. Kết quả tự động trên không thay thế bằng chứng gán tay độc lập và không xác nhận trạng thái CVAT hiện tại. Tám REVIEW của bản cuối vẫn được giữ nguyên.

### Bước 7 — Tái chạy công cụ tạo nhãn ban đầu

Công cụ bonus là [auto_prelabel.py](../../src/auto_prelabel.py), được OpenCode hỗ trợ triển khai và Codex kiểm tra. Công cụ xuất JSON detection/COCO17, không tự quyết định seat, age, belt hay chuyển COCO17 sang ID theo phía ảnh. Cần bộ model và mã phụ thuộc tại `E:/VIN/seg`, Docker image `cvat.pytorch.sam3:latest` và GPU hỗ trợ CUDA; chúng không nằm trong fork public.

Lệnh PowerShell chạy từ gốc repo, sử dụng thư mục kết quả mới để giữ bản đã có:

```powershell
docker run --rm --gpus all -e PYTHONDONTWRITEBYTECODE=1 -e OMP_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -v "E:/VIN/seg:/work:ro" -v "${PWD}:/lab" cvat.pytorch.sam3:latest python /lab/src/auto_prelabel.py --stage detect --output /lab/work/reproduce
docker run --rm --gpus all -e PYTHONDONTWRITEBYTECODE=1 -e OMP_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -v "E:/VIN/seg:/work:ro" -v "${PWD}:/lab" cvat.pytorch.sam3:latest python /lab/src/auto_prelabel.py --stage pose --output /lab/work/reproduce
```

Detection đã chạy trên 20 ảnh; pose chạy trên tám ảnh theo manifest. Kiểm tra bổ sung xác nhận công cụ từ chối ghi đè khi không có `--overwrite`, từ chối bbox NaN/Inf hoặc suy biến, và giữ thứ tự COCO17 trong JSON. Nhóm đối chiếu kết quả với JPEG gốc trước khi chấp nhận; confidence của model không được dùng thay trạng thái visible.

### Bước 8 — Phạm vi bàn giao

Hồ sơ có TEAM, bốn báo cáo cá nhân, báo cáo nhóm, bốn XML, manifest, phiếu QC và review log. JPEG, prelabel, checkpoint và thông tin đăng nhập được giữ ngoài phần commit. Bản nộp được đánh dấu bằng tag `day22-submission`; mỗi thành viên nộp cùng URL fork bằng tài khoản LMS cá nhân.

Nhóm đề xuất Release theo nhãn đã xác nhận, chưa có kết quả chấm gold của Coach. Tám R_PENDING vẫn được giữ và giải thích trong review log. Nhóm xác nhận đã gán tay độc lập nhưng chưa cung cấp đường dẫn hai bản riêng để đối chiếu; báo cáo không coi before/after là bằng chứng hai lượt độc lập.
