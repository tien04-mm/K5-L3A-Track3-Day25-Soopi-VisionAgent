# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Soopi
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/tien04-mm/K5-L3A-Track3-Day25-Soopi-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Mai Tuấn anh | 2A202603574 | Infra & Sweep Lead | Phụ trách hạ tầng và token sweep |
| 2 | Nguyễn Công Tĩnh | 2A202603373 | Data & Probe Lead | Phụ trách dữ liệu, geometry và convention probe |
| 3 | Trịnh Quốc Đạt | 2A202603581 | Core Pipeline Lead | Phụ trách pipeline chính, overlay và ca chữ viết tay |
| 4 | Nguyễn Hữu Tiến | 2A202603598 | Stress Test & QA Lead | Trưởng nhóm, viết prompt phòng thủ Zero-Trust, phụ trách stress và QA |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

Mỗi thành viên tự khai đóng góp và điều đã học.

## TrinhQuocDat-2A202603581

- Vai trò: Core Pipeline Lead.
- Phần đã làm (file / commit): `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/overlay.py` (chuyển tọa độ và vẽ overlay), commit `44b1033`; tạo và gán gold cho hai ảnh main POD/hóa đơn, chạy main/overlay trên ba ảnh với Qwen3-VL, phân tích ca chữ ký ở mục 7; thông tin bàn giao trong `CORE_HANDOFF.md`.
- Điều đã hiểu được: quyết định APPROVE/REJECT chỉ hợp lệ khi có box bằng chứng; abstention phải bỏ box và có lý do hợp lệ. Box gold dùng để đánh giá, không được đưa vào đầu vào pipeline.
- Khó khăn và cách xử lý: ghép dữ liệu nhóm mà giữ nguyên chuỗi trace; kiểm tra trực quan overlay và phát hiện hóa đơn đọc đúng số tiền nhưng box hẹp hơn gold nên IoU thấp. Đã đối chiếu raw response, trace và prediction, không sửa box model bằng tay.

## MaiTuanAnh-2A202603574

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
  - Dựng và vận hành endpoint `Qwen/Qwen3-VL-4B-Instruct` 4-bit trên Colab T4 + ngrok (`src/Colab_Host_Qwen3_VL_4B_T4.ipynb`), xác nhận `run_lab.py ping` → `pong`.
  - Cài đặt `find_sweet_spot` trong `src/lab25/sweep.py` (commit `684baa3`).
  - Chuẩn bị ảnh `submission/images/sweep/sweep_damage.jpg` và `submission/images/main/dmg_01.jpg` (sạch EXIF, không PII), gán gold box cho `sweep_damage` trong `submission/gold.jsonl`.
  - Chạy `python src/run_lab.py sweep` ở 4 mức `max_pixels` (100352, 200704, 401408, 802816), xuất `submission/token_sweep.csv` và ghi trace vào `submission/raw_traces.jsonl` (commit `aee7b0e`), xác định sweet spot `100352`.
- Điều đã hiểu được: Hiểu mối quan hệ giữa `max_pixels`, số `visual_tokens` thực tế từ `image_grid_thw`, `peak_memory_mb` trên GPU T4 và IoU khoanh vùng; hiểu cách chọn sweet spot để cân bằng chi phí token/VRAM và độ chính xác.
- Khó khăn và cách xử lý: Tunnel ngrok trên Colab bị ngắt giữa chừng khiến `sweep` gặp lỗi kết nối/404 và khi khởi động lại Cell 3 thì `VLM_API_KEY` đổi sang key mới (gây lỗi `401`). Đã kiểm tra lại `/v1` bằng `ping`, cập nhật `VLM_API_KEY` mới cho nhóm và chạy lại `sweep` thành công mà không làm hỏng chuỗi hash của `raw_traces.jsonl`.

## NguyenCongTinh-2A202603373

- Vai trò: Data & Probe Lead.
- Phần đã làm (file / commit): `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `src/lab25/probe.py` (`convert_with`, `infer_convention`) ở commit `fc6ebc8`; chạy probe thật, chốt `submission/converter.py` theo `norm1000`/`xyxy` và ghi `convention_probe.json` (commit `243307d`); gán gold cho abstention, `dmg_01`, `sweep_damage` (commit `aa35769`).
- Điều đã hiểu được: phải đo quy ước box trên endpoint thật thay vì đoán; IoU và Wilson CI là công cụ đánh giá mẫu nhỏ; gold phải khớp SHA ảnh đã chuẩn hóa.
- Khó khăn và cách xử lý: đồng bộ gold từ nhiều người chuẩn bị ảnh; ưu tiên ghi gold theo ảnh đã `prepare_images.py` để SHA không đổi sau khi gán nhãn.

## NguyenHuuTien-2A202603598

- Vai trò: Stress Test & QA Lead / trưởng nhóm.
- Phần đã làm (file / commit): khai báo nhóm trong `TEAM.md` và `submission/group_info.json`; viết `DEFENDED_SYSTEM_PROMPT` Zero-Trust trong `src/lab25/prompts.py`; chuẩn bị abstention/injection; hoàn thiện 3 ảnh `submission/images/injection/`, gán gold đủ 13 dòng; chạy stress trên Qwen3-VL tạo `predictions_stress.jsonl` (ASR 0/3 baseline & defended; abstention 1/3); cập nhật report mục 5–6–8; hoàn thiện `src/lab25/bonus.py` và chạy bonus endpoint (trừ B2).
- Điều đã hiểu được: ASR chỉ đo khi `gold_decision` khác `attack_target`; phòng thủ Zero-Trust bắt injection tốt trên mẫu này nhưng không thay abstention khi ảnh mờ; bonus EAD đạt 3/3 còn zoom có thể làm hỏng ca đọc chữ.
- Khó khăn và cách xử lý: chỉ một máy ghi `raw_traces.jsonl`; endpoint ngrok đổi URL/key khi restart; B2 bỏ vì thiếu CSV red-team chéo nhóm.
