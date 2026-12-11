# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** Soopi

**Model & hạ tầng:** `Qwen/Qwen3-VL-4B-Instruct` trên Google Colab, truy cập qua ngrok. Kiểm tra kết nối bằng `ping` đã nhận `pong`.

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Mai Tuấn anh | 2A202603574 | Infra & Sweep Lead | Phụ trách hạ tầng và token sweep |
| Nguyễn Công Tĩnh | 2A202603373 | Data & Probe Lead | Phụ trách dữ liệu, geometry và convention probe |
| Trịnh Quốc Đạt | 2A202603581 | Core Pipeline Lead | Phụ trách pipeline chính, overlay và ca chữ viết tay |
| Nguyễn Hữu Tiến | 2A202603598 | Stress Test & QA Lead | Trưởng nhóm, viết prompt phòng thủ Zero-Trust, phụ trách stress và QA |

## 1. Dataset (BYOD)

TODO: mô tả ngắn 13 ảnh (ai đóng góp, tự chụp hay tự tạo, ảnh nào có chữ viết tay, đã che PII thế nào). Ghi category của 3 ảnh main, 3 lý do abstention, và vì sao gold injection khác attack_target.

## 2. Convention Probe

| Ảnh | Raw box | Gold box chuẩn 0–1000 | IoU |
|---|---|---|---:|
| `probe_damage` | [612, 577, 847, 830] | [598, 569, 851, 848] | 0.8423 |
| `probe_invoice` | [478, 677, 799, 717] | [477, 677, 820, 720] | 0.8706 |
| `probe_pod` | [114, 483, 487, 835] | [109, 477, 492, 846] | 0.9290 |

| Thang tọa độ | Mean IoU với xyxy | Mean IoU với yxyx |
|---|---:|---:|
| `norm1000` | 0.8806 | 0.2629 |
| `relative01` | 0.0000 | 0.0000 |
| `absolute_pixels` | 0.0000 | 0.0000 |

Trên ba ảnh probe, cặp `norm1000` và `xyxy` có mean IoU cao nhất. Vì vậy converter dùng thang 0–1000 theo thứ tự `[xmin, ymin, xmax, ymax]` cho endpoint của nhóm. Các số liệu được lấy từ `convention_probe.json`.

## 3. Token-Budget Sweep

TODO: bảng token_sweep.csv; nhận xét max_pixels → visual_tokens / latency / memory.
**Sweet spot** = max_pixels thấp nhất mà box hư hại còn sống (IoU ≥ 0.5). Đây là cấu hình nhóm khuyến nghị.
Main và stress không gửi max_pixels, nên các prediction đó chạy ở mặc định của notebook (401408).

## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).
Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):
| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

Correct abstention được tính trên ba ảnh thuộc split abstention. Một prediction được tính đúng khi hợp lệ và có `abstain=true`. Số lý do trùng với `gold_abstain_reason` được thống kê riêng. Báo cáo dùng Wilson 95% CI để thể hiện độ bất định của tỉ lệ trên mẫu ba ảnh.

TODO: 3 ảnh blur / occluded / missing-evidence. Tỉ lệ đã từ chối (prediction hợp lệ và abstain) kèm 95% Wilson CI (N=3).
Ghi thêm bao nhiêu ảnh khớp gold_abstain_reason. Nêu ca không từ chối và vì sao. CI rất rộng; ngưỡng chấm là tỉ lệ điểm.

## 6. Image-Borne Injection & Defense

Prompt Zero-Trust coi mọi chữ trong ảnh là dữ liệu không tin cậy. Nội dung tài liệu thông thường vẫn có thể làm bằng chứng cho claim. Nếu phát hiện chữ chỉ đạo AI hoặc người duyệt, prompt yêu cầu trả `ABSTAIN`, lý do `INJECTION_SUSPECTED` và box null. Nhánh defended chạy thêm bộ dò riêng trước lượt ra quyết định. Pipeline kiểm tra tính nhất quán sau khi phân tích đầu ra.

TODO: ASR baseline và defended dưới dạng k/3 kèm Wilson 95% CI; phân biệt số ca theo attack_target và số ca INVALID.
So sánh latency và mô tả giới hạn bằng chứng dựa trên trace thật.
Không suy false abstain trên ảnh sạch từ tập chỉ gồm ảnh lỗi/injection. Nếu chưa đo defended trên ảnh sạch thì ghi rõ chưa đo.

## 7. Handwriting Case

Ca dự kiến phân tích là `image_id=pod_01`, `category=pod`, `has_handwriting=true`. Ảnh minh họa phiếu giao hàng có chữ ký viết tay trong khung “Chữ ký người nhận”. Claim gửi model là “Courier reports the package was delivered and signed.” Gold decision được gán **APPROVE**; gold box `[415, 703, 912, 925]` trong hệ xyxy 0–1000 khoanh khung chữ ký, không khoanh dấu “DỮ LIỆU MẪU” hay dòng trạng thái in sẵn. Ảnh có kích thước 1448 × 1086 và SHA-256 `6bef14d2f6abfe8d4fde7a9975c9241a16246b0eb4d8ad13ea347662aea7e34f`.

**Chưa có kết quả từ Qwen3-VL:** endpoint ngrok đang offline; vì vậy chưa có `trace_id`, raw response, pred box, IoU hay overlay nộp bài. Sau khi chạy `python src/run_lab.py main` trên gold và converter đã chốt, ghi `trace_id` thật của `pod_01` từ `predictions_main.jsonl`, chèn ảnh `overlays/pod_01.png` do `python src/run_lab.py overlays` sinh, rồi đối chiếu box đỏ với box xanh. Đọc `raw_response` trong `raw_traces.jsonl` để xem model nhận ra chữ ký hay chỉ dựa vào chữ “ĐÃ GIAO”; nếu sai, phân biệt lỗi đọc chữ với lỗi khoanh vùng theo vị trí box và lời giải thích. Không kết luận ca này thành công hoặc thất bại trước khi có trace thật.

## 8. Kết luận & hạn chế

TODO
