#!/usr/bin/env python3
"""Sinh danh sách action `key` (từng ký tự một) để gõ lệnh vào CMD trong VM qua Remote Desktop Manager.

Vì sao: gõ `type` vào phiên RDP bị lỗi ("aaaa"), phải gửi TỪNG PHÍM bằng computer_batch action "key".
Dấu "=" không gõ được -> tránh lệnh có "=".

Usage:
  python3 -I vm_keys.py 'net stop ninjarmmagent & time /t'            -> JSON actions (in ra stdout)
  python3 -I vm_keys.py --focus 700,650 --cls 'sc start ninjarmmagent & time /t'
Dán nguyên mảng JSON vào computer_batch.actions (sau khi đã request_full_control + đưa RDM ra trước).
"""
import json, sys

MAP = {' ': 'space', ':': 'shift+semicolon', '\\': 'backslash', '*': 'shift+8', '.': 'period',
       '"': "shift+'", '&': 'shift+7', '|': 'shift+\\', '/': '/', '-': 'minus',
       '>': 'shift+period', '<': 'shift+comma', ',': 'comma', ';': 'semicolon', "'": "'",
       '(': 'shift+9', ')': 'shift+0', '%': 'shift+5', '!': 'shift+1', '?': 'shift+slash'}

def keys(cmd):
    out = []
    for c in cmd:
        if c == '=':
            sys.exit("Dấu '=' không gõ được qua RDP — đổi lệnh khác.")
        if c in '_{}[]':
            sys.exit(f"Ký tự {c!r} không gõ tin cậy qua RDP (shift+minus ra '-') — dùng wildcard * hoặc upload file qua NinjaOne File Browser.")
        if c.isupper():
            out.append({'action': 'key', 'text': 'shift+' + c.lower()})
        else:
            out.append({'action': 'key', 'text': MAP.get(c, c)})
    return out

def main():
    a = sys.argv[1:]
    focus = None; cls = False
    if '--focus' in a:
        i = a.index('--focus'); focus = [int(v) for v in a[i + 1].split(',')]; del a[i:i + 2]
    if '--cls' in a:
        a.remove('--cls'); cls = True
    cmd = ' '.join(a)
    acts = []
    if focus:
        acts.append({'action': 'left_click', 'coordinate': focus, 'action_summary': 'Focuses VM CMD window'})
    if cls:
        acts += keys('cls') + [{'action': 'key', 'text': 'Return', 'action_summary': 'Clears CMD'}]
    acts += keys(cmd) + [{'action': 'key', 'text': 'Return', 'action_summary': 'Runs command in VM CMD'}]
    print(json.dumps(acts, ensure_ascii=False))

if __name__ == '__main__':
    main()
