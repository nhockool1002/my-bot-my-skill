#!/usr/bin/env python3
"""Kiểm tra NGHIÊM NGẶT ảnh bằng chứng trước khi upload lên uTest.

Fail nếu:
  1. Có màu cam của Claude (khung viền cam, label "Claude is working here", vệt thao tác chuột cam).
  2. Không có thanh địa chỉ ở trên cùng (dải đầu ảnh phải là thanh URL sáng màu, không phải header trang).
  3. Ảnh quá nhỏ (< 1000px ngang) -> khó đọc.

Usage: python3 -I check_screenshot.py <img> [img ...]   (exit 1 nếu có ảnh fail)
Cần: ffmpeg, numpy.
Lưu ý: ảnh chụp CMD/VM (RDM) không có thanh địa chỉ -> dùng --no-addressbar cho các ảnh đó.
"""
import subprocess, sys, json
import numpy as np

def load(path):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height", "-of", "json", path], capture_output=True, text=True, check=True)
    s = json.loads(probe.stdout)["streams"][0]
    w, h = s["width"], s["height"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(int)

def orange_mask(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # Cam Claude ~ (200-235, 95-130, 60-95)
    return (r > 185) & (g > 80) & (g < 140) & (b < 110) & (r - g > 70) & (g - b > 15)

def check(path, need_addr=True):
    a = load(path)
    h, w, _ = a.shape
    errs = []
    if w < 1000:
        errs.append(f"ảnh hẹp {w}px (<1000)")
    m = orange_mask(a)
    border = np.concatenate([m[:, :8].ravel(), m[:, -8:].ravel(), m[-8:, :].ravel()])
    if border.mean() > 0.2:
        errs.append(f"có khung viền cam ({border.mean():.0%} viền)")
    total = int(m.sum())
    if total > 1500:
        ys, xs = np.nonzero(m)
        errs.append(f"có {total} px màu cam (label/thao tác chuột?) quanh x≈{int(np.median(xs))}, y≈{int(np.median(ys))}")
    if need_addr:
        # Ô URL (omnibox) của Chrome: dải xám trung tính (225-245) chạy ngang ~10%..60% chiều rộng
        # ở 3.5% chiều cao đầu ảnh. Trang web thuần (NinjaOne/uTest) không có dải này.
        top = a[: max(20, int(h * 0.035))]
        r, g, b = top[..., 0], top[..., 1], top[..., 2]
        gray = (abs(r - g) < 5) & (abs(g - b) < 5) & (r > 222) & (r < 246)
        frac = gray[:, int(w * .1):int(w * .6)].mean()
        if frac < 0.4:
            errs.append(f"không có thanh địa chỉ ở đầu ảnh (omnibox {frac:.0%} < 40%) -> phải ghép bằng compose_screenshot.sh")
    return errs

def main():
    args = sys.argv[1:]
    need_addr = True
    if "--no-addressbar" in args:
        need_addr = False
        args.remove("--no-addressbar")
    bad = 0
    for p in args:
        e = check(p, need_addr)
        print(("FAIL " if e else "OK   ") + p + ("" if not e else "  -> " + "; ".join(e)))
        bad += bool(e)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
