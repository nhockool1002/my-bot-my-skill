---
name: STAMPA_Design_Stamp_Professional
description: Thiết kế con dấu hộ chiếu SVG nhất quán cho ứng dụng du lịch "Stampa — Your E-Passport Memories" (project cá nhân, KHÔNG phải uTest) — cho một địa danh lẻ hoặc cả bộ dấu hàng loạt cho mọi tỉnh thành của một hay nhiều quốc gia (đã có sẵn dữ liệu + script cho TOÀN THẾ GIỚI — đủ 249 mã ISO 3166-1 + Kosovo + Vùng Bắc Cực: 238 quốc gia/vùng lãnh thổ, 3.459 tỉnh/bang/vùng, mọi châu lục và Nam Cực). Mỗi điểm đến luôn có đủ 4 khuôn hải quan (tròn / chữ nhật bo góc / oval / bát giác, kèm khuôn đề xuất theo loại địa danh) × 4 biến thể màu (mặc định, màu phụ, nền tối, chưa đến); biểu tượng địa danh line-art, mực tối đa 2 màu theo khu vực, chữ 3 dòng (bản gốc + ISO, tên viết HOA, ngày đóng); trả SVG thuần viewBox 180x180 kèm tên biểu tượng và microcopy VI/EN. Dùng ngay khi người dùng nói "tạo stamp cho …", "vẽ con dấu …", "thiết kế dấu hộ chiếu …", "bộ stamp cho [quốc gia]", "làm dấu cho tất cả tỉnh …", "thêm quốc gia vào bộ dấu Stampa" — dù không nhắc tên skill.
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
| Châu Âu | `#2E5885` / `#4A4E8C` |
| Châu Mỹ | `#5E4B8A` / `#A35C36` |
| Châu Phi | `#8C6B23` / `#5F6B2E` |
| Châu Đại Dương | `#1D6B73` / `#2D6E5A` |
| Vùng cực (Nam Cực, Bắc Cực, đảo cận cực) | `#355C7D` / `#5A6F8A` |

Màu nhấn duy nhất: `#D9553F` (ink-red) — chỉ cho **1 điểm nhỏ** trên biểu tượng (mặt trời,
đèn hải đăng, lá cờ…) **và** dòng ngày đóng.

### Biến thể màu (luôn xuất đủ 4)

| Biến thể | Mực | Nhấn | Dùng khi |
| --- | --- | --- | --- |
| `primary` | màu khu vực #1 | `#D9553F` | Mặc định, nền sáng |
| `alt` | màu khu vực #2 (khu vực chỉ có 1 màu → dùng lại #1) | `#D9553F` | Phân biệt 2 điểm gần nhau |
| `dark` | bản sáng của màu khu vực (bảng dưới) | `#D9553F` | Nền tối — app chạy dark-first, mực tối sẽ chìm |
| `unvisited` | `#A3A8A4` | `#A3A8A4` | Chưa đến: đơn sắc xám, dòng ngày = `· · ·` |

Mực nền tối theo khu vực (đã kiểm trên nền #121412): Đông Nam Á `#7CC49A` · Đông Á `#E8938B` ·
Bắc Á `#93BAD6` · Trung Á `#7CC6D0` · Nam Á `#EDA474` · Tây Á `#E2AB7C` · Châu Âu `#8FB1DB` · Châu Mỹ `#B3A6DD` · Châu Phi `#D9BC74` · Châu Đại Dương `#7FC8CF` · Vùng cực `#A9C6DE`. Khu vực khác: làm sáng màu #1
đến khi đọc rõ trên nền tối, giữ cùng sắc độ.

## 4. Chữ & bố cục

Font: `'Be Vietnam Pro', 'Noto Sans', 'Noto Sans Thai', 'Noto Sans Lao', 'Noto Sans Khmer', sans-serif`
cho 2 dòng trên/dưới (thêm font Noto theo hệ chữ bản gốc: Thai, Lao, Khmer, Myanmar, SC/TC/JP/KR, Arabic, Hebrew, Devanagari, Bengali, Sinhala, Thaana, Tibetan, Georgian, Armenian — xem `FONT` trong `scripts/build.py`); `ui-monospace, 'SF Mono', Menlo, monospace`
cho dòng ngày. Mọi chữ căn giữa (`text-anchor="middle"`, x=90).

| Dòng | Cỡ / kiểu | Nội dung |
| --- | --- | --- |
| Trên | 9.5px, `700`, `letter-spacing="1.4"` | `[Chữ bản gốc] • [TÊN QUỐC GIA] • [ISO-2]` — VD `京都 • JAPAN • JP` |
| Dưới | 14px, `800` | Tên tỉnh/thành viết HOA, giữ dấu — VD `LÂM ĐỒNG` |
| Ngày | 9.5px monospace, `fill="#D9553F"` | `DD MMM YYYY` — VD `13 DEC 2026` |

- Quốc gia dùng chữ Latin (Việt Nam, Malaysia, Indonesia, Philippines…) → bỏ đoạn bản gốc:
  `VIỆT NAM • VN`, `PHILIPPINES • PH`.
- Dòng trên dài quá, lùi dần: `bản gốc • QUỐC GIA • ISO` → `bản gốc • ISO` → `bản gốc` → `QUỐC GIA • ISO` → `ISO`;
  chọn dạng dài nhất mà co bằng `textLength` không quá ~25% (khuôn BÁT GIÁC hẹp ở đỉnh, hay rơi xuống dạng ngắn).
  Rút gọn tên bản gốc kiểu hành chính dài (`Новосибирская область` → `Новосибирская обл.`).
- Chữ phải xuôi chiều trái→phải ở cấp dòng; chữ Ả Rập / Hebrew / Thaana tự hiển thị phải→trái trong đoạn của nó — không cần xử lý thêm.
- Viết HOA tên tiếng Thổ / Azerbaijan đúng chính tả: `i → İ`, `ı → I` trước khi `upper()` (KIRKLARELİ).
- Luôn escape XML (`&` → `&amp;`) cho mọi chuỗi chữ — tên như "Taipa & Coloane" làm hỏng SVG nếu quên.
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

- `data.py` — danh sách điểm đến Đông Nam Á: `slug|Tên|Chữ bản gốc|khuôn đề xuất (C/R/O/G)|icon|Địa danh VI|Địa danh EN`,
  mỗi quốc gia một khối + `COUNTRIES` (dấu quốc gia) + `COUNTRY_EN`; cuối file gộp các module khu vực khác:
  `data_ea` (CN 31, HK 4, MO 2, TW 22), `data_ea2` (JP 47, KR 17, KP 13, MN 22), `data_na_ca` (RU-châu Á 27,
  KZ 20, UZ 14, KG 9, TJ 5, TM 6), `data_sa` (IN 36, PK 7, BD 8, NP 7, BT 20, LK 9, MV 21, AF 34),
  `data_wa1` (TR 81, IR 31, IQ 19, GE 12, AM 11, AZ 14, CY 6), `data_wa2` (SA 13, AE 7, QA 8, BH 4, KW 6, OM 11,
  YE 22, JO 12, IL 6, PS 16, LB 9, SY 14), `data_extra` (EG — chỉ Bán đảo Sinai 2; CX 2 và CC 2, lãnh thổ Úc ở Ấn Độ Dương, xếp mực Đông Nam Á).
  Châu Âu (`REGION="EU"`): `data_eu1` (FR 13 chính quốc, MC 4, BE 11, NL 12, LU 12, CH 26, LI 11, AT 9, DE 16), `data_eu2` (GB 12, IE 26,
  IM 1, JE 1, GG 3, GI 1, ES 19, PT 20, AD 7), `data_eu3` (IT 20, SM 9, VA 2, MT 6, SI 12, HR 21, BA 12, ME 25, AL 12, GR 14),
  `data_eu4` (NO 15, SJ 2, SE 21, FI 19, DK 5, FO 6, IS 8, EE 15, LV 5, LT 10), `data_eu5` (PL 16, CZ 14, SK 8, HU 20, RO 42, BG 28,
  RS 25, XK 7, MK 8, MD 37), `data_eu6` (UA 27, BY 7, `RU_EU` 56 = phần châu Âu của Nga).
  `data_overseas`: Pháp hải ngoại theo đại dương — `FR_AM` 6 (mực châu Mỹ), `FR_AF` 3 (mực châu Phi), `FR_OC` 4
  (mực châu Đại Dương), đều alias về FR — và Greenland `GL` 6 (mực châu Mỹ).
  Châu Mỹ / châu Phi / châu Đại Dương / vùng cực: `data_am1..am5` (Bắc Mỹ; Trung Mỹ; Caribe; Nam Mỹ nam/bắc), `data_af1..af6`
  (Bắc Phi; Sudan & Sừng châu Phi; Tây Phi; Trung Phi; Đông Phi; Nam Phi), `data_oc`, `data_polar` (AQ theo điểm địa lý — không theo
  yêu sách; `ARC` = Vùng Bắc Cực, mã riêng ngoài ISO; BV, HM, GS). REGION dùng mã TIỂU VÙNG (AMN/AMC/AMS, AFN/AFW/AFC/AFE/AFS)
  để gallery nhóm; `REGION_INK` trong `build.py` quy về bảng mực châu lục. Ai Cập: `EG` (châu Phi) + `EG_SINAI` (Tây Á).
  `iso_check.py` đối chiếu đủ 249 mã ISO (mã nằm trong nước khác — Åland, vùng hải ngoại Pháp — khai báo trong `INSIDE`).
  Gallery: SVG trong `stamps.json` thay chuỗi font bằng `§F§`/`§M§` để giảm dung lượng (trang tự thay lại).
  Nước chữ Latin: tên hiển thị = tên BẢN ĐỊA có dấu (Bayern, Andalucía), cột bản gốc trống. Khối phụ của nước đã có
  dấu quốc gia dùng khoá riêng + `ISO_ALIAS` trong `build.py` (`RU_EU` → RU: file ở `svg/*/RU/`, manifest có `group`).
  Tên ghép 1 từ quá dài: chèn ngắt mềm U+00AD vào dữ liệu (`Zachodnio\u00adpomorskie`) → build xuống dòng có gạch nối. Mỗi module: `REGION` (mã khu vực hoặc dict theo nước), `COUNTRIES`,
  `COUNTRY_EN`, `BLOCKS`. Đông Nam Á: VN 63 (trước sáp nhập), TH 77, LA 18, KH 25, MM 15, MY 16, SG 5, ID 38, PH 83, BN 4, TL 14.
- `icons.py` (82) + `icons_x1..x14` (160: châu Á, châu Âu, hải ngoại/Greenland, 48 icon châu Mỹ/Phi/Đại Dương/vùng cực — mô tả trong `new_icons.md`) = 242 biểu tượng line-art.
- `build.py` — màu mực theo khu vực (`INKS`, `ink_for`), bố cục chữ tự động (đo độ rộng theo hệ chữ, tách 2 dòng
  ở dấu cách/gạch nối, lùi dạng dòng trên, co chữ), xuất `svg/<biến thể>/<mã quốc gia>/<slug>--<khuôn>.svg`
  (dấu quốc gia: slug `_country`), `manifest.json` (khu vực, khuôn đề xuất, địa danh, microcopy, đường dẫn 16 file)
  và `gallery/stamps.json` (SVG dùng `var(--ink)`, `var(--acc)`, `§DATE§`).
- `check.py data <module>` / `check.py icons <module>` — kiểm số trường, slug, khuôn, icon hợp lệ, ≤12 path, toạ độ trong vùng vẽ.
- `preview.py icons <tên…> -o out.png` / `preview.py country <ISO> -o out.png` — bảng ảnh xem trước để duyệt bằng mắt.
- Thêm quốc gia / khu vực mới: viết module dữ liệu mới (thêm vào danh sách gộp cuối `data.py`), vẽ icon còn thiếu
  thành module `icons_xN` (thêm vào danh sách gộp đầu `build.py`) + dòng trong `new_icons.md`, chạy `check.py`,
  `build.py`, duyệt ảnh `preview.py`; kiểm chữ tràn khung trong TRÌNH DUYỆT (getBBox) vì librsvg bỏ qua `textLength`.
  Việc lớn có thể chia agent song song: mỗi agent 1 module dữ liệu hoặc 1 nhóm icon.
- Danh sách đơn vị: cấp 1 chính thức hiện hành của từng nước / ISO 3166-2, không bình luận chính trị;
  địa danh chọn trung lập (du lịch, thiên nhiên, kiến trúc, khảo cổ), tránh tượng đài chính trị / quân sự.
- Tên chữ bản gốc (Thái, Lào, Khmer, Myanmar, Dzongkha, Dhivehi, Gruzia, Armenia…) nên được người bản xứ soát trước khi phát hành.
