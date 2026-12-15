#!/bin/zsh
# Ghép ảnh bằng chứng "từ thanh địa chỉ trở xuống", không khung cam / label "Claude is working here".
#
# Usage: compose_screenshot.sh <window_full.jpg> <viewport.jpg> <out.png> [box ...]
#   window_full.jpg : app_screenshot (computer-use, scale 1) của CỬA SỔ Chrome đang hiển thị ĐÚNG tab/URL cần chụp
#                     -> chỉ lấy dải thanh địa chỉ (URL thật).
#   viewport.jpg    : screenshot của Claude in Chrome (computer.screenshot, save_to_disk) -> nội dung trang SẠCH
#                     (extension screenshot không chứa khung cam, không chứa label).
#   box             : tuỳ chọn, khung đỏ đánh dấu, dạng x:y:w:h theo toạ độ ảnh viewport gốc.
#
# Vì sao ghép: app_screenshot của cửa sổ thì có thanh địa chỉ nhưng dính khung cam + label;
# screenshot của extension thì sạch nhưng không có thanh địa chỉ. Ghép dải URL (cửa sổ) + trang (extension).
set -e
win=$1; page=$2; out=$3; shift 3
PW=$(sips -g pixelWidth "$page" | awk '/pixelWidth/{print $2}')
draw=""
for b in "$@"; do
  IFS=: read x y w h <<< "$b"
  draw="${draw},drawbox=x=${x}:y=${y}:w=${w}:h=${h}:color=red:t=3"
done
# Dải thanh địa chỉ: tỉ lệ 30/840 -> 67/840 chiều cao cửa sổ (tab strip bị bỏ, chỉ giữ hàng URL).
# Trang: cắt 2px viền trái/trên, 18px phải (thanh cuộn), 14px dưới.
ffmpeg -v error -y -i "$win" -i "$page" -filter_complex \
 "[0]crop=iw:ih*37/840:0:ih*30/840,scale=${PW}:-2[a];[1]crop=iw-18:ih-14:2:2${draw},scale=${PW}:-2[b];[a][b]vstack" "$out"
echo "ok $out"
