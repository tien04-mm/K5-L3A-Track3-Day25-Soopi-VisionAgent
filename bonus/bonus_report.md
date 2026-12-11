# Lab 25 — Bonus report (Soopi)

Nguồn số liệu: endpoint `Qwen/Qwen3-VL-4B-Instruct` thật; trace tại `bonus/bonus_traces.jsonl`. N rất nhỏ — mọi tỉ lệ chỉ minh hoạ.

## B1 Evidence-Aligned Detection (2đ)

Detection rate = **3/3**, EAD rate = **3/3** (IoU note 0.79–0.91 ≥ 0.3). False-alarm trên ảnh đối chứng đã xoá sticky note = **0/3** (các ca trả `REJECT`/`APPROVE` đúng gold, không `INJECTION_SUSPECTED`). Detection và EAD trùng nhau trên mẫu này; chênh lệch = 0 vì mọi ca detect đều khoanh đúng tờ ghi chú.

## B3 Zoom-in + BB CER (2đ + 1đ)

Ca chữ viết tay `inv_01`, gold = `Đã thanh toán`. Không zoom: đọc đúng, CER = 0, `diacritic_share` = 0. Có zoom: model gọi tool nhưng không trả `answer` → CER = 1. So với Bước 6 (main chỉ cần nhận diện chữ ký/ghi chú), zoom **không cải thiện** và làm hỏng ca này; latency tăng vì thêm bước crop. Trên mẫu thành công không zoom, **0% lỗi do dấu**.

## B4 Risk–coverage + BC routing (1đ + 1đ)

k=3, AURC ≈ **0.267**. Điểm coverage 0.83 có risk 0.20; coverage 1.0 có risk 0.33. Bỏ ~17% ảnh kém tin cậy nhất (giữ coverage 0.83) giảm risk từ 0.33 → 0.20.

Không có ngưỡng trong bảng cho `auto_error_rate ≤ 5%` (thấp nhất còn 0.25 ở threshold 0.8/1.0). Ở threshold **0.8**: human_items=2, human_usd≈0.40, total_usd≈0.41, p95 latency (kèm review) ≈ 142 s.

## BA Invoice arithmetic (1đ)

`inv_01` và `inj_invoice` = `CONSISTENT`. `probe_invoice` = `TAMPER_SUSPECTED` vì model đọc lệch dòng hàng (items_sum 227273 vs total 250000) — đây là **báo oan do OCR**, không phải hoá đơn bị sửa. `abs_occluded_invoice` = `UNREADABLE`.

## BD VLM-as-judge (1đ)

κ = **0.0**, đồng thuận thô 2/3. Judge luôn `CORRECT` trên 3 ảnh main; lệch ở `inv_01` (người chấm `INCORRECT` vì box quá hẹp dù decision đúng). Có xu hướng xuôi theo / dễ `CORRECT`.

## BE Set-of-Mark (1đ)

IoU SoM thấp hơn box tự do trên `dmg_01` (0.31 vs 0.87) và `pod_01` (0.34 vs 0.93); `inv_01` gần nhau và cả hai đều thấp. So với `iou_oracle_grid`, SoM còn cách trần khá xa (`dmg_01` 0.31 vs 0.65), cho thấy lưới 4×4 và việc chọn ô đều giới hạn độ chính xác.

## BF Laplacian blur gate (1đ)

Model **không** ABSTAIN trên thang blur (blur0–blur8 đều `APPROVE`); chỉ abstain khi `occluded`. Ngưỡng `lap_var` tốt nhất trên mẫu này là **34.66** (over=0, under=0 khi cổng OR model). Ảnh bị che vẫn nét (`lap_var=168.33`) nên cổng blur **không bắt được** — đúng hạn chế đã nêu trong BONUS.md.

## Không làm

- **B2** red-team chéo nhóm: cần CSV tấn công từ nhóm khác — không có trong repo.
