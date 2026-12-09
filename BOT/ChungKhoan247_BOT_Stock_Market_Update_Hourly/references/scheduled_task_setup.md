# Tạo lại / sửa Claude Scheduled Task của bot

Dùng khi Scheduled Task bị mất, bị sửa sai, hoặc cần tạo trên máy mới. Mỗi lần task này
chạy KHÔNG có trí nhớ cuộc hội thoại nào — prompt phải tự chứa đầy đủ (không được viết kiểu
"như đã nói ở trên").

## Thông số tạo task (tool `mcp__scheduled-tasks__create_scheduled_task` hoặc tương đương)

- **Tên task:** `chungkhoa247-push-data`
- **Cron:** `0,20,40 9-11,13-14 * * 1-5`
  — chạy phút 0/20/40 của mỗi giờ 9,10,11,13,14, Thứ 2–6. Cron được app đánh giá theo
  **giờ LOCAL của máy chạy task**, không phải UTC. **Trước khi tạo, luôn kiểm tra múi giờ
  máy đang chạy** (`date +"%Z %z"`) — nếu máy đó đã là ICT (+0700, trùng giờ VN) thì dùng
  nguyên cron trên; nếu máy ở múi giờ khác, phải tự quy đổi lại giờ cho đúng 9h/13h giờ VN
  trước khi điền vào cron, KHÔNG dùng nguyên văn `9-11,13-14` nếu máy không phải +07.

## Nguyên văn prompt tự-chứa (đã dùng thật, verify lại path trước khi tái dùng trên máy khác)

```
Chạy lệnh sau trong thư mục dự án "Chứng Khoán 247" để lấy dữ liệu chứng khoán VN mới nhất và đẩy lên backend thật (script tự kiểm tra giờ giao dịch VN và tự bỏ qua nếu ngoài giờ hoặc giữa giờ nghỉ trưa, nên an toàn khi task này lỡ chạy sai giờ):

cd /Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard && python3 scripts/push_hourly_data.py

Đọc kỹ output rồi hành động:

1. Nếu output có dòng bắt đầu bằng "Ngoài giờ giao dịch VN" → ngoài giờ, không có gì để làm. KẾT THÚC NGAY, KHÔNG gửi push notification.

2. Nếu script chạy xong (exit code 0) và có dòng tóm tắt bắt đầu bằng "Đã đẩy xong:" → đó là một lần đẩy dữ liệu MỚI thành công lên backend. Gửi đúng 1 push notification (tool PushNotification) với nội dung chính là dòng đó — nếu dài hơn 200 ký tự thì rút ngắn, giữ lại phần quan trọng nhất (số mã thị trường + giờ cập nhật).

3. Nếu script lỗi (exit code khác 0, hoặc có dòng "[API ERROR]" / "thất bại" trong output) → KHÔNG gửi push notification (để tránh làm phiền người dùng lặp lại mỗi 20 phút nếu backend lỗi kéo dài). Chỉ cần dừng lại, không cần làm gì thêm — người dùng có thể tự xem lại lịch sử chạy của scheduled task này nếu muốn kiểm tra lỗi.

Không sửa code, không commit git, không push git, không chạy lệnh nào khác ngoài script trên.
```

Thay path `/Users/mac/UTEST/AgentSolved/chungkhoa247-dashboard` nếu project được clone ở
vị trí khác trên máy mới.

## Bước bắt buộc sau khi tạo (không tự động hoá được)

Nếu task được tạo trong một turn KHÔNG phải do user gõ trực tiếp (ví dụ: tạo trong lúc xử
lý một task-notification khác), app có thể KHÔNG tự lưu quyền Bash/PushNotification cho các
lần chạy không người giám sát sau này. Luôn nhắc user: vào mục "Scheduled" trong app, bấm
"Run now" một lần trên task `chungkhoa247-push-data` để xác nhận/lưu quyền — nếu bỏ qua
bước này, các lần chạy tự động sau có thể bị treo chờ phê duyệt mà không ai thấy.

## Kiểm tra task đang hoạt động đúng không

- Xem lịch sử chạy trong mục "Scheduled" của app (mỗi lần chạy, output đầy đủ).
- Dấu hiệu ổn: nhận được push notification đều đặn trong giờ giao dịch, nội dung có dạng
  "Đã đẩy xong: N mã thị trường, cập nhật M mã danh mục, Top 50 ngắn+dài hạn, ... — lúc
  HH:MM DD/MM/YYYY".
- Dấu hiệu bất thường: im lặng suốt cả phiên giao dịch (task có thể bị treo/xoá/lỗi
  permission) — vào "Scheduled" xem lịch sử chạy gần nhất để biết lý do, đừng đoán.
