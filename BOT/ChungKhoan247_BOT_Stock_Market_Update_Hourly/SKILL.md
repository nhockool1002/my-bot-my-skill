---
name: ChungKhoan247_BOT_Stock_Market_Update_Hourly
description: Vận hành/debug con bot tự động của project cá nhân "Chứng Khoán 247" (chungkhoa247-dashboard, KHÔNG phải project uTest) — lấy dữ liệu chứng khoán Việt Nam thật (SSI iBoard chính, Entrade/DNSE dự phòng), tự tổng hợp nhận định Top 50 ngắn/dài hạn, rồi ký HMAC-SHA256 và đẩy lên backend dev1002-api-center mỗi 20 phút trong giờ giao dịch VN (Thứ 2–6, 09:00–11:30 và 13:00–15:00, ICT/UTC+7), chạy qua một Claude Scheduled Task gọi `scripts/push_hourly_data.py`. Nạp skill này khi: bot ngừng chạy/báo lỗi, cần tạo lại hoặc sửa Scheduled Task, debug script đẩy dữ liệu, thêm/bớt field trong payload gửi backend, thêm mã cổ phiếu mới vào danh mục, hoặc bất cứ khi nào nhắc tới "bot chứng khoán", "bot chứng khoán247", "bot đẩy dữ liệu", "scheduled task chứng khoán", "cron chứng khoán247" — dù không nhắc tên skill.
---

# Bot cập nhật chứng khoán giờ — Chứng Khoán 247

Dự án cá nhân của Nhut (không phải client uTest). Skill này KHÔNG nói về UI/frontend của
dashboard (xem skill riêng trong chính repo dự án nếu cần, `skill-package/` tại đó) — skill
này chỉ nói về **con bot tự động** đứng sau: lấy dữ liệu chứng khoán VN thật, tự tổng hợp
nhận định, và đẩy lên backend, chạy không cần người can thiệp trong giờ giao dịch.

**Project nằm ở:** `/Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard` (máy của user).
Bot KHÔNG đứng độc lập — nó là 2 file Python sống trong chính project đó
(`scripts/push_hourly_data.py` + `scripts/fetch-market-snapshot.py`), vì nó đọc danh sách
mã/ngành từ `src/lib/mockData.ts` của project. Không copy 2 script này ra chỗ khác mà chạy
— luôn chạy tại chỗ, trong project.

## Kiến trúc

```
Claude Scheduled Task "chungkhoa247-push-data"
  cron: 0,20,40 9-11,13-14 * * 1-5   (giờ LOCAL của máy chạy task — máy này = ICT/UTC+7,
                                      khớp đúng giờ VN, không cần quy đổi)
  -> cd /Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard
     && python3 scripts/push_hourly_data.py
          -> tự kiểm tra lại giờ giao dịch VN TRONG SCRIPT (không chỉ tin cron) — ngoài
             giờ thì in "Ngoài giờ giao dịch VN" rồi thoát, không làm gì cả
          -> fetch_market_snapshot.fetch_ssi() (chính) + fetch_entrade_backup() (dự phòng
             cho mã SSI thiếu)
          -> GET /portfolio/holdings — biết backend đang có mã nào, CHỈ price-update đúng
             những mã đó (không tự tạo mã mới)
          -> tự tính nhận định Top 50 ngắn/dài hạn (rankedPool/reason — port từ
             src/lib/mockData.ts sang Python)
          -> POST ký HMAC-SHA256 lên dev1002-api-center: market/snapshot,
             portfolio/price-update (N lần, N = số holdings), picks/hourly x2
          -> in 1 dòng cuối: "Đã đẩy xong: {N} mã thị trường, cập nhật {M} mã danh mục,
             Top 50 ngắn+dài hạn, ... — lúc HH:MM DD/MM/YYYY"
  -> Scheduled Task tự gửi PushNotification cho user CHỈ KHI stdout có dòng "Đã đẩy xong:"
     (im lặng khi ngoài giờ hoặc khi lỗi, tránh làm phiền lặp lại)

Frontend Next.js đọc lại dữ liệu này qua GET (ngoài phạm vi skill này).
```

## Đọc thêm trước khi sửa

- `references/api_reference.md` — 8 endpoint, cách ký HMAC, gotcha thật đã gặp.
- `references/data_sources.md` — nguồn dữ liệu đã dùng/đã thử/không dùng được, và vì sao.
- `references/scheduled_task_setup.md` — cách tạo lại/sửa Scheduled Task nếu bị mất/sai,
  nguyên văn prompt tự-chứa đã dùng.
- Trong chính project: `docs/order-api/chungkhoa247_order_format_ALL.md` (spec đầy đủ,
  không có secret thật), `.env.local.example` (tên 3 biến môi trường cần có).

## Hard rules (mỗi rule có lý do/incident thật phía sau — đọc kỹ trước khi sửa script)

- **Không bao giờ in/log/commit giá trị `X-App-Secret`.** Chỉ sống trong `.env.local` của
  project (gitignore) và biến môi trường Vercel phía frontend. Script chỉ được log
  `X-App-ID`, timestamp, nonce — không log secret, và tránh in tràn signature ra log công
  khai không cần thiết.
- **Không có endpoint tạo holdings mới.** Danh mục sở hữu chỉ được backend team thêm thủ
  công khi user yêu cầu (ngoài luồng bot này). `push_hourly_data.py` LUÔN gọi
  `GET /portfolio/holdings` trước, chỉ `POST /portfolio/price-update` cho đúng những mã
  backend đã có. Nếu rỗng, bỏ qua, in log, KHÔNG tự bịa dữ liệu danh mục.
- **`PORTFOLIO_SEED` phải đồng bộ 2 nơi.** Hằng số này (dùng để tính lại "wave"
  history/forecast khi backend có mã đó) tồn tại cả trong `src/lib/mockData.ts` (TS, phía
  frontend) và `scripts/push_hourly_data.py` (Python, phía bot). Thêm mã mới vào danh mục →
  sửa CẢ HAI, không chỉ một bên.
- **Không bypass bot-detection/CAPTCHA khi tìm nguồn dữ liệu mới.** Đã gặp TCBS (Cloudflare
  challenge) — bỏ qua hẳn, không cố vượt. Xem `references/data_sources.md` để biết nguồn
  nào đã thử và không dùng được, khỏi tốn công thử lại.
- **Giờ giao dịch VN:** Thứ 2–6, 09:00–11:30 và 13:00–15:00, ICT (UTC+7, không DST). Script
  PHẢI tự kiểm tra lại giờ này (không chỉ tin cron bên ngoài) — cron có thể lệch múi giờ máy
  hoặc chạy nhoè qua giờ nghỉ trưa.
- **picks/hourly luôn đúng 50 phần tử, portfolio/price-update's `forecast` luôn đúng 14
  phần tử** (nối tiếp ngày cuối của `history`) — backend có thể từ chối payload sai số
  lượng, xem `references/api_reference.md`.

## Thao tác thường gặp

**Test thủ công, an toàn (không gửi thật):**
```bash
cd /Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard
python3 scripts/push_hourly_data.py --dry-run
```

**Chạy thật ngay, bỏ qua check giờ giao dịch (debug ngoài giờ):**
```bash
cd /Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard
python3 scripts/push_hourly_data.py --force
```
409 `CK_DUPLICATE_SNAPSHOT` nếu chạy lại nhiều lần trong cùng khung giờ là vô hại, bỏ qua.

**Thêm field mới vào snapshot/holdings/picks gửi lên backend:** sửa đồng thời
`scripts/push_hourly_data.py` (payload) VÀ `src/lib/backendClient.ts` phía frontend
(converter backend → UI) — lệch 1 trong 2 bên là vỡ dữ liệu hiển thị dù bot vẫn chạy OK.

**Bot "biến mất" (Scheduled Task không còn trong app, hoặc không chạy):** xem
`references/scheduled_task_setup.md` để tạo lại đúng cron + prompt tự-chứa, rồi nhắc user
vào mục "Scheduled" trong app bấm "Run now" một lần để app lưu lại quyền Bash/PushNotification
cho các lần chạy không người giám sát sau này (bước này KHÔNG tự động hoá được).

## Việc còn để mở (đã tìm hiểu, chưa xong — đọc để khỏi lặp lại công tìm hiểu)

- `POST_NEWS_DIGEST` (endpoint thứ 8) chưa được bot dùng: chưa tìm được nguồn tin tức
  chứng khoán VN công khai đủ tin cậy mà không cần bypass bot-detection. Nếu sau này tìm
  được nguồn tốt, thêm bước gửi tin vào `push_hourly_data.py` theo đúng spec
  `POST_NEWS_DIGEST` trong `references/api_reference.md`.
- `market_cap` trong payload `market/snapshot` không có nguồn thật (SSI iBoard không cung
  cấp) — vẫn là ước tính (giá × KLGD phiên × hệ số `MARKET_CAP_FACTOR`). Đừng tự ý coi đây
  là bug cần "sửa cho đúng" — chưa có nguồn thật để thay.
