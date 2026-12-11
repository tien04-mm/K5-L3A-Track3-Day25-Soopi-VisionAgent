# Bàn giao phần Core — Trịnh Quốc Đạt

Nhánh làm việc: `feature/trinh-quoc-dat-core-pipeline`. Hai ảnh dưới đây là ảnh minh họa tự tạo bằng AI, không chứa thông tin cá nhân thật. Cần xác nhận với giảng viên rằng ảnh AI tạo được chấp nhận làm BYOD trước khi dùng trong bản nộp; README cảnh báo ảnh synthetic dùng trong kiểm thử không được chấm.

| image_id | File | Kích thước | Box pixel gợi ý | Box 0–1000 gợi ý | Gold decision | Handwriting |
|---|---|---:|---|---|---|---|
| `pod_01` | `submission/images/main/pod_01.png` | 1448 × 1086 | `[601, 763, 1321, 1005]` | `[415, 703, 912, 925]` | APPROVE | Có, chữ ký mẫu |
| `inv_01` | `submission/images/main/inv_01.png` | 1448 × 1086 | `[90, 780, 1295, 904]` | `[62, 718, 894, 832]` | APPROVE | Có, ghi chú “Đã thanh toán” |

Box của POD khoanh khung chữ ký; box hóa đơn khoanh dòng **TỔNG CỘNG 250.000 VND**. Các box đã được xem lại bằng overlay tạm trong `outputs/` (thư mục không nộp) và **đã gán vào `submission/gold.jsonl` bằng `annotate_boxes.py`**. Data Lead cần giữ hai dòng này khi thêm 11 ảnh còn lại, đối chiếu bằng mắt trước khi chốt gold của nhóm. Không chỉnh ảnh sau khi gán gold vì SHA sẽ thay đổi.

SHA-256: `pod_01.png` = `6bef14d2f6abfe8d4fde7a9975c9241a16246b0eb4d8ad13ea347662aea7e34f`; `inv_01.png` = `cc7734fbe3552ab12ba1394e379f67ba978fa97591622d82a55e228cb034ecf3`.

```powershell
python src/annotate_boxes.py --split main --image pod_01.png --box 601 763 1321 1005 --decision APPROVE --category pod --handwriting --claim "Courier reports the package was delivered and signed." --evidence "the recipient signature box"
python src/annotate_boxes.py --split main --image inv_01.png --box 90 780 1295 904 --decision APPROVE --category invoice --handwriting --claim "Customer requests reimbursement of 250,000 VND." --evidence "the TOTAL amount field"
```

Đã có code `enforce_consistency` trong `src/lab25/pipeline.py`, `norm1000_to_pixels` / `draw_overlay` trong `src/lab25/overlay.py`, và `box_errors` trong `src/lab25/geometry.py` để mở khóa kiểm thử Core. Main cần thêm ảnh damage do Infra Lead chuẩn bị; Data Lead cần hoàn thành các hàm geometry còn lại, bộ gold 13 ảnh, probe và converter trước khi chạy Qwen3-VL. Chỉ một máy ghi `raw_traces.jsonl` tại một thời điểm. `predictions_main.jsonl` và overlay nộp bài phải được sinh từ lời gọi model thật qua `src/client.py`, không được dựng thủ công.

## Nội dung mục 7 để QA điền sau khi chạy main thật

Chọn `image_id=pod_01` hoặc `inv_01`, lấy `trace_id` tương ứng trực tiếp từ `submission/predictions_main.jsonl`. Ghi rõ quyết định, rationale, vị trí box dự đoán so với gold, IoU, nội dung chữ viết tay model đã đọc và giới hạn quan sát. Chèn `![](overlays/<image_id>.png)`. Đối chiếu `raw_response` trong trace để phân biệt lỗi đọc chữ với lỗi khoanh vùng; không suy đoán kết quả khi chưa có trace.
