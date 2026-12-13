# Khung SVG dựng sẵn và vùng chữ an toàn

Mỗi khuôn dưới đây là một bộ xương hoàn chỉnh: thay `INK` bằng màu khu vực, thay 3 dòng chữ, rồi
chèn biểu tượng vào `<g id="landmark">`. Độ rộng an toàn = độ rộng tối đa của dòng chữ tại toạ độ y
đó (đã trừ lề tới viền trong) — dùng làm giá trị `textLength` khi dòng quá dài.

| Khuôn | y dòng trên | rộng an toàn | y tên | rộng an toàn | y ngày | rộng an toàn |
| --- | --- | --- | --- | --- | --- | --- |
| TRÒN | 46 | 108 | 128 | 116 | 146 | 84 |
| CHỮ NHẬT | 46 | 136 | 128 | 136 | 144 | 136 |
| OVAL | 57 | 86 | 118 | 110 | 133 | 78 |
| BÁT GIÁC | 46 | 90 | 128 | 116 | 146 | 76 |

Tên 2 dòng: TRÒN / CHỮ NHẬT / BÁT GIÁC dùng y 116 và 131, ngày 147 (tròn) hoặc 146, biểu tượng
`transform="translate(90 54) scale(0.82) translate(-90 -54)"`. OVAL dùng y 109 và 123, ngày 134,
biểu tượng `translate(90 60) scale(0.6) translate(-90 -54)`. OVAL 1 dòng: biểu tượng
`translate(90 61) scale(0.74) translate(-90 -54)` vì dòng trên đã hạ xuống y=57.

Ước lượng độ rộng: 9.5px bold + letter-spacing 1.4 ≈ 7.4 px/ký tự Latin (CJK ≈ 11 px/ký tự);
14px ExtraBold ≈ 9.8 px/ký tự; 9.5px monospace ≈ 5.8 px/ký tự.

## TRÒN

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180">
  <g fill="none" stroke="INK">
    <circle cx="90" cy="90" r="78" stroke-width="2.6"/>
    <circle cx="90" cy="90" r="71" stroke-width="1.2" stroke-dasharray="3 3"/>
  </g>
  <g id="landmark" fill="none" stroke="INK" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><!-- 8–12 path, x 48..132, y 54..106 --></g>
  <g text-anchor="middle" fill="INK" font-family="'Be Vietnam Pro', 'Noto Sans', sans-serif">
    <text x="90" y="46" font-size="9.5" font-weight="700" letter-spacing="1.4">VIỆT NAM • VN</text>
    <text x="90" y="128" font-size="14" font-weight="800">TÊN ĐIỂM ĐẾN</text>
  </g>
  <text x="90" y="146" text-anchor="middle" font-size="9.5" fill="#D9553F" font-family="ui-monospace, 'SF Mono', Menlo, monospace">13 DEC 2026</text>
</svg>
```

## CHỮ NHẬT BO GÓC

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180">
  <g fill="none" stroke="INK">
    <rect x="12" y="24" width="156" height="132" rx="14" stroke-width="2.6"/>
    <rect x="18" y="30" width="144" height="120" rx="10" stroke-width="1.2" stroke-dasharray="3 3"/>
  </g>
  <g id="landmark" fill="none" stroke="INK" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"></g>
  <g text-anchor="middle" fill="INK" font-family="'Be Vietnam Pro', 'Noto Sans', sans-serif">
    <text x="90" y="46" font-size="9.5" font-weight="700" letter-spacing="1.4">VIỆT NAM • VN</text>
    <text x="90" y="128" font-size="14" font-weight="800">TÊN ĐIỂM ĐẾN</text>
  </g>
  <text x="90" y="144" text-anchor="middle" font-size="9.5" fill="#D9553F" font-family="ui-monospace, 'SF Mono', Menlo, monospace">13 DEC 2026</text>
</svg>
```

## OVAL

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180">
  <g fill="none" stroke="INK">
    <ellipse cx="90" cy="90" rx="80" ry="64" stroke-width="2.6"/>
    <ellipse cx="90" cy="90" rx="73" ry="57" stroke-width="1.2" stroke-dasharray="3 3"/>
  </g>
  <g id="landmark" fill="none" stroke="INK" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" transform="translate(90 61) scale(0.74) translate(-90 -54)"></g>
  <g text-anchor="middle" fill="INK" font-family="'Be Vietnam Pro', 'Noto Sans', sans-serif">
    <text x="90" y="57" font-size="9.5" font-weight="700" letter-spacing="1.4">VIỆT NAM • VN</text>
    <text x="90" y="118" font-size="14" font-weight="800">TÊN ĐIỂM ĐẾN</text>
  </g>
  <text x="90" y="133" text-anchor="middle" font-size="9.5" fill="#D9553F" font-family="ui-monospace, 'SF Mono', Menlo, monospace">13 DEC 2026</text>
</svg>
```

Với OVAL, bọc biểu tượng trong `<g transform="translate(90 61) scale(0.74) translate(-90 -54)">`.

## BÁT GIÁC

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180">
  <g fill="none" stroke="INK" stroke-linejoin="round">
    <polygon points="163.9,120.6 120.6,163.9 59.4,163.9 16.1,120.6 16.1,59.4 59.4,16.1 120.6,16.1 163.9,59.4" stroke-width="2.6"/>
    <polygon points="157.4,117.9 117.9,157.4 62.1,157.4 22.6,117.9 22.6,62.1 62.1,22.6 117.9,22.6 157.4,62.1" stroke-width="1.2" stroke-dasharray="3 3"/>
  </g>
  <g id="landmark" fill="none" stroke="INK" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"></g>
  <g text-anchor="middle" fill="INK" font-family="'Be Vietnam Pro', 'Noto Sans', sans-serif">
    <text x="90" y="46" font-size="9.5" font-weight="700" letter-spacing="1.4">VIỆT NAM • VN</text>
    <text x="90" y="128" font-size="14" font-weight="800">TÊN ĐIỂM ĐẾN</text>
  </g>
  <text x="90" y="146" text-anchor="middle" font-size="9.5" fill="#D9553F" font-family="ui-monospace, 'SF Mono', Menlo, monospace">13 DEC 2026</text>
</svg>
```

Toạ độ bát giác: bán kính đỉnh 80 (ngoài) và 73 (trong), xoay 22.5° để có cạnh phẳng ở trên/dưới.
