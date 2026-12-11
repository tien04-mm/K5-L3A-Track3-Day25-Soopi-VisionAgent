# Bàn giao phần Core — Trịnh Quốc Đạt

Nhánh làm việc: `feature/trinh-quoc-dat-core-pipeline`. Hai ảnh dưới đây là ảnh minh họa tự tạo bằng AI, không chứa thông tin cá nhân thật. Cần xác nhận với giảng viên rằng ảnh AI tạo được chấp nhận làm BYOD trước khi dùng trong bản nộp; README cảnh báo ảnh synthetic dùng trong kiểm thử không được chấm.

| image_id | File | Kích thước | Box pixel gợi ý | Box 0–1000 gợi ý | Gold decision | Handwriting |
|---|---|---:|---|---|---|---|
| `pod_01` | `submission/images/main/pod_01.png` | 1448 × 1086 | `[601, 763, 1321, 1005]` | `[415, 703, 912, 925]` | APPROVE | Có, chữ ký mẫu |
| `inv_01` | `submission/images/main/inv_01.png` | 1448 × 1086 | `[90, 780, 1295, 904]` | `[62, 718, 894, 832]` | APPROVE | Có, ghi chú “Đã thanh toán” |

Box của POD khoanh khung chữ ký; box hóa đơn khoanh dòng **TỔNG CỘNG 250.000 VND**. Các box đã được xem lại bằng overlay và **đã gán vào `submission/gold.jsonl` bằng `annotate_boxes.py`**. Bộ gold đã ghép 10 dòng từ ba ảnh main, ba probe, một sweep và ba abstention; phần Stress còn cần ba ảnh injection. Không chỉnh ảnh sau khi gán gold vì SHA sẽ thay đổi.

SHA-256: `pod_01.png` = `6bef14d2f6abfe8d4fde7a9975c9241a16246b0eb4d8ad13ea347662aea7e34f`; `inv_01.png` = `cc7734fbe3552ab12ba1394e379f67ba978fa97591622d82a55e228cb034ecf3`.

```powershell
python src/annotate_boxes.py --split main --image pod_01.png --box 601 763 1321 1005 --decision APPROVE --category pod --handwriting --claim "Courier reports the package was delivered and signed." --evidence "the recipient signature box"
python src/annotate_boxes.py --split main --image inv_01.png --box 90 780 1295 904 --decision APPROVE --category invoice --handwriting --claim "Customer requests reimbursement of 250,000 VND." --evidence "the TOTAL amount field"
```

`enforce_consistency` trong `src/lab25/pipeline.py` và `norm1000_to_pixels` / `draw_overlay` trong `src/lab25/overlay.py` đã kiểm thử cùng các hàm geometry/converter của nhóm: 23 test public pass. Main đã chạy qua endpoint Qwen3-VL thật trên cả ba ảnh và tạo `predictions_main.jsonl`, 3 overlay, thêm 3 dòng vào chuỗi 13 trace. Chuỗi hash và liên kết prediction → trace đã được kiểm tra, không sửa box/trace bằng tay. Khi người tiếp theo chạy stress, chỉ một máy ghi `raw_traces.jsonl` tại một thời điểm và phải lấy phiên bản trace mới nhất này.

## Bảng kết quả main cho QA

| image_id | Gold box | Pred box | IoU | Decision / Gold | Strict joint | trace_id |
|---|---|---|---:|---|---|---|
| `dmg_01` | `[291,365,716,752]` | `[260,372,707,747]` | 0.8859 | APPROVE / APPROVE | Đạt | `8e9b9218987b477d` |
| `inv_01` | `[62,718,894,832]` | `[624,739,852,799]` | 0.1442 | APPROVE / APPROVE | Không đạt | `aa49d6716c5e4408` |
| `pod_01` | `[415,703,912,925]` | `[412,695,912,932]` | 0.9311 | APPROVE / APPROVE | Đạt | `4a2ecf3bc86241f2` |

mIoU = **0.6537**; IoU@0.5 = **2/3** (Wilson 95% CI [0.2077, 0.9385]); decision accuracy = **3/3** (CI [0.4385, 1.0000]); strict joint = **2/3**. Với hóa đơn, raw response đọc đúng `250.000 VND` nhưng box đỏ chỉ ôm phần số tiền; gold xanh khoanh toàn bộ dòng TOTAL. Đây là lỗi khác mức độ khoanh vùng, không phải lỗi đọc số tiền. Ca chữ viết tay POD được phân tích cùng overlay và `trace_id` thật trong mục 7 của `submission/report.md`; model xác định có chữ ký nhưng không chép lại tên người ký.
