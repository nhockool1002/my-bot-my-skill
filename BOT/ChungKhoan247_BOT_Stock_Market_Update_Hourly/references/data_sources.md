# Nguồn dữ liệu chứng khoán VN — đã thử gì, dùng gì, vì sao

Đọc trước khi đề xuất "thử thêm nguồn khác" — nhiều nguồn đã thử thật và không dùng được,
khỏi tốn công thử lại đúng những nguồn này.

## Đang dùng

- **SSI iBoard** (`iboard-query.ssi.com.vn/stock/exchange/{hose,hnx,upcom}`) — nguồn
  CHÍNH. Không cần auth, lấy theo cả sàn một lần (nhanh, 1 request/sàn).
- **Entrade/DNSE** (`services.entrade.com.vn/chart-api/v2/ohlcs/stock`) — nguồn DỰ PHÒNG,
  chỉ dùng để bù mã SSI thiếu trong lần fetch đó. Giá khớp sát SSI (đã đối chiếu thật trên
  mã VCB lúc tích hợp). Hạn chế: chỉ lấy được từng mã một lần gọi, không có endpoint lấy
  hàng loạt — vì vậy không dùng thay SSI làm nguồn chính, chỉ bù thiếu.

## Đã thử, KHÔNG dùng được (đừng thử lại trừ khi có thông tin mới)

- **VNDirect finfo-api** — bị chặn mạng/DNS từ máy chạy bot (trả về private IP, timeout).
- **TCBS public API** — có Cloudflare bot-challenge. Theo đúng nguyên tắc của dự án: không
  cố bypass bot-detection dưới bất kỳ hình thức nào, kể cả khi có cách kỹ thuật để vượt.
  Bỏ hẳn nguồn này.
- **CafeF** (`s.cafef.vn`, `cafef.vn` Ajax endpoint) — lỗi redirect khi gọi trực tiếp.
- **24hmoney** — 404.
- **VietCap** — 400.
- **DNSE market-watch board endpoint** (khác với `chart-api/v2/ohlcs/stock` ở trên, đây là
  một endpoint "board" khác của cùng DNSE) — 404. Không nhầm 2 endpoint này với nhau.
- **Nguồn tin tức chứng khoán VN công khai, đủ tin cậy, không cần bypass bot-detection** —
  chưa tìm được trong thời gian hợp lý. `POST_NEWS_DIGEST` vẫn chưa được bot dùng (xem
  SKILL.md "Việc còn để mở").

## Mã không có ở cả 2 nguồn

Một số mã (ví dụ DAG, nhóm Nhựa & Bao bì tại thời điểm viết skill này — có thể do tạm ngưng
giao dịch) không có ở cả SSI lẫn Entrade. Xử lý: dùng giá trung bình ngành, đánh dấu
`isEstimated: true`, loại khỏi xếp hạng Top 50 (không đưa vào `rankedPool`/tính điểm), và
nêu rõ trong lý do hiển thị nếu mã đó vẫn xuất hiện ở đâu đó trong UI. Market cap cũng
không có nguồn thật từ SSI iBoard — luôn là ước tính (giá × KLGD phiên × hệ số), gắn nhãn
"(ước tính)".
