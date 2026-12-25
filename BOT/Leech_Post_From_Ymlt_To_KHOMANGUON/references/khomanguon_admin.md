# Trang quản trị KHOMANGUON (https://v2.khomanguon.org)

| Việc | Đường dẫn / cách làm |
|---|---|
| Danh sách bài | `/admin/posts` (bảng tải chậm, đợi ~6 giây). Kiểm tra trùng game/phiên bản trước khi tạo; lấy link bài cũ liên quan |
| Thư viện ảnh | `/admin/media-library` (`/admin/media` là 404) |
| Bài mới | `/admin/posts/new`; sau khi lưu URL đổi thành `/admin/posts/<id>` |

## Upload ảnh
- Input "+ Tải tệp lên" nhận nhiều file; dùng `file_upload` với đường dẫn trong `web/` (mỗi lần dưới 10 MB).
- Watermark KHOMANGUON.ORG tự chèn — giữ nguyên mặc định.
- 13 ảnh mất khoảng 1–2 phút; đợi tới khi hiện "Đã tải lên N tệp."
- Lấy URL (đảo ngược vì ảnh mới nhất đứng đầu), giữ qua điều hướng bằng `window.name`:

```js
const N = 13; // số ảnh vừa upload
window.name = [...document.images].map(i => (i.getAttribute('src')||'').split('?')[0])
  .filter(s => s.includes('/posts/')).slice(0, N).reverse().join(' ');
```
Đối chiếu lại bằng ảnh chụp màn hình trước khi gắn chú thích (thứ tự có thể lệch).

## Soạn bài
- Trình soạn là TipTap:
```js
const ed = document.querySelector('.ProseMirror').editor;
ed.commands.clearContent(); ed.commands.insertContent(html);
```
  (`html` gồm h2, p, ul/ol > li > p, blockquote, a, img có `alt`.)
- Tiêu đề, Tóm tắt, Danh mục (select), Meta title (≤60), Meta description (≤160): `form_input`.
- Tag: bấm các nút tag sẵn có; thiếu thì gõ tag mới rồi Enter. Ví dụ đã có: `silkroad`, `con duong to lua`,
  `volam`, `JX Offline`, `hiep khach`, `yulgang`, `9D`, `cuu long tranh ba`, `Game Việt Hoá`.
- "Ảnh đại diện" → "Chọn ảnh" → chọn trong tab R2 → "Chọn ảnh".
- Danh mục: Game PC, Game Mobile, Pokémon, Khoá học, Phần mềm, Game Giả Lập, Server Game,
  Mã nguồn Game, Mã nguồn Web/App. Server/offline game → **Server Game**.
- "DOWNLOAD CONFIG" để trống (chỉ cấu hình được sau khi lưu, và người dùng tự thêm link).
