# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | TODO | TODO | Infra & Sweep Lead | TODO |
| 2 | TODO | TODO | Data & Probe Lead | TODO |
| 3 | TODO | TODO | Core Pipeline Lead | TODO |
| 4 | TODO | TODO | Stress Test & QA Lead | TODO |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## TrinhQuocDat-2A202603581

- Vai trò: Core Pipeline Lead.
- Phần đã làm (file / commit): `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/overlay.py` (chuyển tọa độ và vẽ overlay), commit `44b1033`; bổ sung `geometry.box_errors` để chạy test Core, tạo và gán gold cho hai ảnh main POD/hóa đơn, soạn mục 7 trước khi có trace thật; thông tin bàn giao trong `CORE_HANDOFF.md`.
- Điều đã hiểu được: quyết định APPROVE/REJECT chỉ hợp lệ khi có box bằng chứng; abstention phải bỏ box và có lý do hợp lệ. Box gold dùng để đánh giá, không được đưa vào đầu vào pipeline.
- Khó khăn và cách xử lý: các hàm geometry còn lại, gold nhóm và converter của Data Lead chưa hoàn thành; đã xử lý `box_errors`, chạy test Core và xem lại box trên overlay, chờ dữ liệu đã chốt cùng endpoint hoạt động để chạy model thật và phân tích ca chữ viết tay.
