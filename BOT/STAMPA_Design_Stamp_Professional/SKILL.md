---
name: STAMPA_Design_Stamp_Professional
description: Thiết kế con dấu hộ chiếu SVG nhất quán cho ứng dụng du lịch "Stampa — Your E-Passport Memories" (project cá nhân, KHÔNG phải uTest) — cho một địa danh lẻ hoặc cả bộ dấu hàng loạt cho mọi tỉnh thành của một hay nhiều quốc gia (đã có sẵn dữ liệu + script cho đủ 11 nước Đông Nam Á, 358 tỉnh thành). Mỗi điểm đến luôn có đủ 4 khuôn hải quan (tròn / chữ nhật bo góc / oval / bát giác, kèm khuôn đề xuất theo loại địa danh) × 4 biến thể màu (mặc định, màu phụ, nền tối, chưa đến); biểu tượng địa danh line-art, mực tối đa 2 màu theo khu vực, chữ 3 dòng (bản gốc + ISO, tên viết HOA, ngày đóng); trả SVG thuần viewBox 180x180 kèm tên biểu tượng và microcopy VI/EN. Dùng ngay khi người dùng nói "tạo stamp cho …", "vẽ con dấu …", "thiết kế dấu hộ chiếu …", "bộ stamp cho [quốc gia]", "làm dấu cho tất cả tỉnh …", "thêm quốc gia vào bộ dấu Stampa" — dù không nhắc tên skill.
---

# Stampa — Passport Stamp Designer

Mỗi nơi người dùng đã đến là một con dấu mực trên trang hộ chiếu số của **Stampa — Your
E-Passport Memories**. Skill này đảm bảo hàng nghìn con dấu trông như cùng một bộ, do cùng một
"hải quan" đóng.

- `references/frame_templates.md` — khung SVG dựng sẵn, toạ độ chữ, vùng an toàn cho từng khuôn.
- `references/examples/` — dấu mẫu đúng chuẩn để đối chiếu.
- `scripts/` — bộ sinh dấu hàng loạt (xem §7). Dùng nó cho mọi yêu cầu từ 2 dấu trở lên.

## 1. Quy chuẩn khung hình (frame grammar)

viewBox luôn là `0 0 180 180`, tâm (90, 90). **Mỗi điểm đến luôn được xuất đủ 4 khuôn** để
người dùng / đội thiết kế tự chọn; khuôn theo bảng dưới là **khuôn đề xuất** (ghi rõ trong
`manifest.json` → `recommended` và đánh dấu ★ trong gallery).

| Khuôn | Hình học | Đề xuất cho | slug file |
| --- | --- | --- | --- |
| TRÒN | `circle r=78` + viền trong `r=71` nét đứt | Thành phố, thiên nhiên, núi rừng | `tron` |
| CHỮ NHẬT BO GÓC | `rect 156×132 rx=14` (x=12, y=24) | Cửa khẩu, sân bay quốc tế, điểm cực | `chu-nhat` |
| OVAL | `ellipse rx=80 ry=64` | Biển đảo, vịnh, quần đảo | `oval` |
| BÁT GIÁC | `polygon` 8 cạnh, bán kính đỉnh 80 | Di sản UNESCO, cố đô, kỳ quan kiến trúc | `bat-giac` |

Điểm đến thuộc nhiều loại → khuôn đề xuất theo **lý do nổi tiếng nhất** (Hạ Long → OVAL vì vịnh,
dù cũng là UNESCO; Huế → BÁT GIÁC vì cố đô). Nói rõ lý do chọn khuôn đề xuất.

## 2. Biểu tượng đặc trưng (iconic landmark — bắt buộc)

- Vẽ đúng 1 biểu tượng nhận diện được ngay của điểm đến, đặt trong vùng `x 48..132`, `y 54..106`.
- Ví dụ: Nhật (cổng Torii), Pháp (tháp Eiffel), Ai Cập (kim tự tháp); Đà Nẵng (cầu Rồng),
  Kuala Lumpur (tháp đôi Petronas), Bali (cổng Candi Bentar), Bohol (đồi Sô-cô-la).
- Kỹ thuật nét: `stroke-width="2.1"`, `stroke-linecap="round"`, `stroke-linejoin="round"`,
  `fill="none"`; tối đa 8–12 path cơ bản.
- TUYỆT ĐỐI KHÔNG chèn ảnh chụp (`<image>`), không gradient, không mảng màu đặc lớn.
- Biểu tượng phải là thứ có thật và đúng hình dáng; không chắc hình dáng → dùng cảnh vật có thật
  nhưng chung (đồng lúa, núi, rừng, thác, đảo) và ghi đúng tên địa danh, hoặc hỏi người dùng.
- Thư viện có sẵn 82 biểu tượng trong `scripts/icons.py` — tái dùng trước khi vẽ mới; icon mới
  thêm vào đó để cả bộ dùng chung.

## 3. Hệ màu mực (tối đa 2 màu)

| Khu vực | Màu chủ đạo |
| --- | --- |
| Việt Nam / Đông Nam Á | `#1F4D36` / `#2B6448` |
| Đông Á | `#9E3B3B` / `#3E5B84` |
| Nam Á | `#B55D2B` / `#8F3E3B` |
| Tây Á | `#9C5B2D` / `#A34832` |
| Trung Á | `#1F6A75` / `#276B78` |
| Bắc Á | `#335870` / `#4B5E73` |
| Châu Âu | `#2E5885` |
| Châu Mỹ | `#5E4B8A` / `#A35C36` |
| Châu Phi | `#8C6B23` |
| Châu Đại Dương | `#1D6B73` |

Màu nhấn duy nhất: `#D9553F` (ink-red) — chỉ cho **1 điểm nhỏ** trên biểu tượng (mặt trời,
đèn hải đăng, lá cờ…) **và** dòng ngày đóng.

### Biến thể màu (luôn xuất đủ 4)

| Biến thể | Mực | Nhấn | Dùng khi |
| --- | --- | --- | --- |
| `primary` | màu khu vực #1 | `#D9553F` | Mặc định, nền sáng |
| `alt` | màu khu vực #2 (khu vực chỉ có 1 màu → dùng lại #1) | `#D9553F` | Phân biệt 2 điểm gần nhau |
| `dark` | `#7CC49A` (mint-trail) | `#D9553F` | Nền tối — app chạy dark-first, mực tối sẽ chìm |
| `unvisited` | `#A3A8A4` | `#A3A8A4` | Chưa đến: đơn sắc xám, dòng ngày = `· · ·` |

## 4. Chữ & bố cục

Font: `'Be Vietnam Pro', 'Noto Sans', 'Noto Sans Thai', 'Noto Sans Lao', 'Noto Sans Khmer', sans-serif`
cho 2 dòng trên/dưới (thêm `Noto Sans Myanmar` khi cần); `ui-monospace, 'SF Mono', Menlo, monospace`
cho dòng ngày. Mọi chữ căn giữa (`text-anchor="middle"`, x=90).

| Dòng | Cỡ / kiểu | Nội dung |
| --- | --- | --- |
| Trên | 9.5px, `700`, `letter-spacing="1.4"` | `[Chữ bản gốc] • [TÊN QUỐC GIA] • [ISO-2]` — VD `京都 • JAPAN • JP` |
| Dưới | 14px, `800` | Tên tỉnh/thành viết HOA, giữ dấu — VD `LÂM ĐỒNG` |
| Ngày | 9.5px monospace, `fill="#D9553F"` | `DD MMM YYYY` — VD `13 DEC 2026` |

- Quốc gia dùng chữ Latin (Việt Nam, Malaysia, Indonesia, Philippines…) → bỏ đoạn bản gốc:
  `VIỆT NAM • VN`, `PHILIPPINES • PH`.
- Dòng trên dài quá: thử bỏ tên quốc gia (`ชัยภูมิ • TH`), rồi mới co bằng `textLength`.
- **Tên dài không vừa 1 dòng → tách 2 dòng** (tách cân theo từ, dấu "–" ở cuối dòng 1) và thu nhỏ
  biểu tượng (xem bảng). Tên 1 từ quá dài → giữ 1 dòng, co bằng `textLength`.
- Toạ độ (y dòng trên / y tên / y ngày; tỉ lệ biểu tượng neo đỉnh):

| Khuôn | 1 dòng tên | 2 dòng tên |
| --- | --- | --- |
| TRÒN | 46 / 128 / 146 | 46 / 116, 131 / 147 — biểu tượng ×0.82 |
| CHỮ NHẬT | 46 / 128 / 144 | 46 / 116, 131 / 146 — biểu tượng ×0.82 |
| OVAL | **57** / 118 / 133 — biểu tượng ×0.74 từ y=61 | 57 / 109, 123 / 134 — biểu tượng ×0.6 từ y=60 |
| BÁT GIÁC | 46 / 128 / 146 | 46 / 116, 131 / 146 — biểu tượng ×0.82 |

  OVAL phải hạ dòng trên xuống y=57 vì đỉnh khuôn quá hẹp cho dòng chữ ở y=46–48.
- `textLength` được trình duyệt hỗ trợ nhưng librsvg (`rsvg-convert`) bỏ qua → ảnh xem trước
  bằng rsvg có thể trông tràn chữ dù trên trình duyệt vẫn vừa; kiểm tra lại trong trình duyệt.
- Gắn id cho app: `stamp-landmark`, `stamp-top`, `stamp-name`, `stamp-date` (app thay ngày thật).

## 5. Định dạng đầu ra

**Một địa danh** ("Tạo stamp cho …"):
1. **Khuôn đề xuất** — mã SVG thuần trong khối ```svg (viewBox 180×180, có `xmlns`, không CSS
   ngoài, không script, không `<image>`), kèm 1 dòng tên biểu tượng + lý do khuôn.
2. **3 khuôn còn lại** — cùng biểu tượng, cùng chữ (lưu file nếu có công cụ ghi file; nếu chỉ trả
   lời trong chat thì đưa cả 3 khối SVG).
3. **1 câu microcopy** song ngữ VI / EN, giọng tò mò, ấm áp, cụ thể, tối đa 1 emoji — VD:
   "Đã đóng dấu Lâm Đồng — sương sớm Đà Lạt chào bạn. / Lâm Đồng stamped — Đà Lạt's morning mist says hi."

**Bộ dấu nhiều địa danh**: dùng `scripts/` (§7) → thư mục SVG + `manifest.json` + gallery; render
ảnh xem trước, tự duyệt bằng mắt từng trang, sửa rồi mới giao.

## 6. Checklist trước khi trả

- [ ] Đủ 4 khuôn, khuôn đề xuất ghi rõ; viền trong nét đứt (`stroke-dasharray="3 3"`, nét 1.2)
- [ ] Biểu tượng ≤ 12 path, nét 2.1 bo tròn, không fill đặc, nằm trong vùng 48..132 × 54..106
- [ ] Tối đa 2 màu: màu khu vực + `#D9553F` ở đúng 2 chỗ (1 điểm biểu tượng + dòng ngày)
- [ ] 3 dòng chữ đúng cỡ, đúng thứ tự, trong vùng an toàn; tên dài đã tách 2 dòng
- [ ] Đủ 4 biến thể màu khi làm bộ dấu
- [ ] Không `<image>`, không gradient, không `<style>` ngoài, không script
- [ ] Có tên biểu tượng + lý do khuôn + microcopy VI/EN

## 7. Làm bộ dấu hàng loạt (`scripts/`)

```bash
python3 scripts/build.py <thư_mục_đầu_ra>
```

- `data.py` — danh sách điểm đến: `slug|Tên|Chữ bản gốc|khuôn đề xuất (C/R/O/G)|icon|Địa danh VI|Địa danh EN`,
  mỗi quốc gia một khối + `COUNTRIES` (dấu quốc gia) + `COUNTRY_EN`. Sẵn đủ 11 nước Đông Nam Á:
  VN 63 (tỉnh trước sáp nhập), TH 77, LA 18, KH 25, MM 15, MY 16, SG 5, ID 38, PH 83, BN 4, TL 14.
- `icons.py` — 82 biểu tượng line-art (danh sách path + 1 accent `{A}`).
- `build.py` — bố cục chữ tự động (đo độ rộng, tách 2 dòng, co chữ), xuất
  `svg/<biến thể>/<mã quốc gia>/<slug>--<khuôn>.svg` (dấu quốc gia: slug `_country`),
  `manifest.json` (khuôn đề xuất, địa danh, microcopy, đường dẫn 16 file) và `gallery/stamps.json`
  (SVG dùng `var(--ink)`, `var(--acc)`, `§DATE§` để trang gallery đổi màu/ngày).
- Thêm quốc gia mới: thêm khối dữ liệu + `COUNTRY_EN` + `COUNTRIES`, vẽ icon còn thiếu, chạy lại,
  render (`rsvg-convert -w 200`) và ghép ảnh (`magick montage`) để duyệt; màu theo khu vực §3
  (hiện `VARIANTS` trong `build.py` đặt cho Đông Nam Á — đổi khi làm khu vực khác).
- Tên chữ bản gốc (Thái, Lào, Khmer, Myanmar…) nên được người bản xứ soát trước khi phát hành.
