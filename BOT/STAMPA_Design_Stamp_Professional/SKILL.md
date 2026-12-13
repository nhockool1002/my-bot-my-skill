---
name: STAMPA_Design_Stamp_Professional
description: Thiết kế con dấu hộ chiếu SVG nhất quán cho ứng dụng du lịch "Stampa — Your E-Passport Memories" (project cá nhân, KHÔNG phải uTest) — cho bất kỳ tỉnh/thành phố/địa danh/quốc gia nào trên thế giới. Chọn 1 trong 4 khung hải quan (tròn / chữ nhật bo góc / oval / bát giác) theo loại điểm đến, vẽ 1 biểu tượng địa danh đặc trưng bằng nét line-art, tô theo hệ màu mực tối đa 2 màu theo khu vực, đặt chữ 3 dòng (bản gốc + ISO, tên viết HOA, ngày đóng), rồi trả về mã SVG thuần viewBox 180x180 kèm tên biểu tượng và 1 câu microcopy ấm áp. Dùng ngay khi người dùng nói "tạo stamp cho …", "vẽ con dấu …", "thiết kế dấu hộ chiếu …", "stamp Stampa", "làm dấu cho tỉnh/quốc gia …", hoặc cần cả bộ dấu cho nhiều điểm đến — dù không nhắc tên skill.
---

# Stampa — Passport Stamp Designer

Mỗi nơi người dùng đã đến là một con dấu mực trên trang hộ chiếu số của **Stampa — Your
E-Passport Memories**. Skill này đảm bảo hàng trăm con dấu (34 tỉnh Việt Nam, rồi Đông Nam Á,
rồi toàn cầu) trông như cùng một bộ, do cùng một "hải quan" đóng.

Đọc `references/frame_templates.md` trước khi vẽ: nó có khung SVG dựng sẵn và toạ độ chữ an
toàn cho từng khuôn. `references/examples/` có 2 con dấu mẫu đúng chuẩn để đối chiếu.

## 1. Quy chuẩn khung hình (frame grammar)

viewBox luôn là `0 0 180 180`, tâm (90, 90). Chọn đúng 1 khuôn theo tính chất điểm đến:

| Khuôn | Hình học | Dùng cho |
| --- | --- | --- |
| TRÒN | `circle r=78` + viền trong `r=71` nét đứt | Thành phố, thiên nhiên, núi rừng |
| CHỮ NHẬT BO GÓC | `rect 156×132 rx=14` (x=12, y=24) | Cửa khẩu, sân bay quốc tế, điểm cực |
| OVAL | `ellipse rx=80 ry=64` | Biển đảo, vịnh, quần đảo |
| BÁT GIÁC | `polygon` 8 cạnh, bán kính đỉnh 80 | Di sản UNESCO, cố đô, kỳ quan kiến trúc |

Điểm đến thuộc nhiều loại → chọn theo **lý do nổi tiếng nhất** của nó (Hạ Long → OVAL vì vịnh,
dù cũng là UNESCO; Huế → BÁT GIÁC vì cố đô). Nói rõ lý do chọn khuôn trong câu trả lời.

## 2. Biểu tượng đặc trưng (iconic landmark — bắt buộc)

- Vẽ đúng 1 biểu tượng nhận diện được ngay của điểm đến, đặt trong vùng `x 48..132`, `y 54..106`.
- Ví dụ: Nhật (cổng Torii), Ấn Độ (Taj Mahal), Pháp (tháp Eiffel), Trung Á (mái vòm / lều
  Yurt), Ai Cập (kim tự tháp); Đà Nẵng (cầu Rồng), Lâm Đồng (đồi thông + hồ), Hà Nội (Khuê Văn Các).
- Kỹ thuật nét: `stroke-width="2.1"`, `stroke-linecap="round"`, `stroke-linejoin="round"`,
  `fill="none"`; tối đa 8–12 path cơ bản.
- TUYỆT ĐỐI KHÔNG chèn ảnh chụp (`<image>`), không gradient, không mảng màu đặc lớn.
- Biểu tượng phải là thứ có thật và đúng hình dáng; không chắc hình dáng → chọn biểu tượng
  khác mà mình chắc, hoặc hỏi người dùng.

## 3. Hệ màu mực (tối đa 2 màu)

Màu chủ đạo (khung, chữ, nét địa danh) theo khu vực — khu vực có 2 mã thì mã thứ nhất là mặc
định, mã thứ hai dùng để phân biệt hai điểm đến gần nhau hoặc khi người dùng yêu cầu:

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
đèn hải đăng, lá cờ…) **và** dòng ngày đóng. Không dùng ở chỗ nào khác.

## 4. Chữ & đa ngôn ngữ

Font: `font-family="'Be Vietnam Pro', 'Noto Sans', sans-serif"` cho 2 dòng trên/dưới,
`font-family="ui-monospace, 'SF Mono', Menlo, monospace"` cho dòng ngày. Mọi chữ căn giữa
(`text-anchor="middle"`, x=90).

| Dòng | Cỡ / kiểu | Nội dung |
| --- | --- | --- |
| Trên | 9.5px, `font-weight="700"`, `letter-spacing="1.4"` | `[Chữ bản gốc] • [TÊN QUỐC GIA] • [ISO-2]` — VD `京都 • JAPAN • JP` |
| Dưới | 14px, `font-weight="800"` | Tên thành phố/tỉnh viết HOA, giữ dấu tiếng Việt — VD `LÂM ĐỒNG` |
| Ngày | 9.5px monospace, `fill="#D9553F"` | `DD MMM YYYY`, tháng tiếng Anh 3 chữ HOA — VD `13 DEC 2026` |

- Tên bản gốc trùng chữ Latin với tên quốc gia (Việt Nam, Pháp…) → bỏ đoạn bản gốc:
  `VIỆT NAM • VN`.
- Dòng dài vượt vùng an toàn (xem `frame_templates.md`) → thêm `textLength` = độ rộng an toàn
  và `lengthAdjust="spacingAndGlyphs"`, không giảm cỡ chữ dưới chuẩn.
- Ngày không được cho → dùng ngày hôm nay.

## 5. Định dạng đầu ra

Khi người dùng yêu cầu "Tạo stamp cho [tên địa danh]", trả về:

1. **Mã SVG thuần** trong khối ```svg — `viewBox="0 0 180 180"`, có `xmlns`, sạch, tự chạy
   (không CSS ngoài, không script, không `<image>`).
2. **Tên biểu tượng đặc trưng** đã chọn + khuôn đã chọn và lý do (1 dòng).
3. **1 câu microcopy ấm áp** kiểu Stampa (song ngữ VI / EN), giọng tò mò, ấm áp, cụ thể, không
   sáo rỗng, tối đa 1 emoji — VD: "Đã đóng dấu Lâm Đồng — sương sớm Đà Lạt chào bạn. /
   Lâm Đồng stamped — Đà Lạt's morning mist says hi."

Nếu có công cụ ghi file: lưu thêm `stampa-<slug>.svg` và, khi có `rsvg-convert`, render PNG
để tự nhìn lại trước khi trả lời (chữ không tràn viền, biểu tượng nằm trong vùng 48..132 × 54..106).

## 6. Checklist trước khi trả

- [ ] Đúng 1 khuôn, đúng kích thước; viền trong nét đứt (`stroke-dasharray="3 3"`, nét 1.2)
- [ ] Biểu tượng ≤ 12 path, nét 2.1 bo tròn, không fill đặc
- [ ] Tối đa 2 màu: màu khu vực + `#D9553F` ở đúng 2 chỗ (1 điểm biểu tượng + dòng ngày)
- [ ] 3 dòng chữ đúng cỡ, đúng thứ tự, nằm trong vùng an toàn
- [ ] Không `<image>`, không gradient, không `<style>` ngoài, không script
- [ ] Có tên biểu tượng + lý do khuôn + microcopy VI/EN
