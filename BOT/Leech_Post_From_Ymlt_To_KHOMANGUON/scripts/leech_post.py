#!/usr/bin/env python3
"""Lấy nội dung + ảnh từ một bài trên ymlt*.vip và nén ảnh cho web.

Dùng:  python3 -I leech_post.py <url> <thu_muc_ra> <ten_ngan_khong_dau>
Kết quả: <out>/original/  <out>/web/*.webp  <out>/post.json  <out>/contact_sheet.jpg
Chỉ tải trang HTML và ảnh; không bao giờ tải file game/source.
"""
import json, os, re, shutil, subprocess, sys, urllib.parse, urllib.request
from html.parser import HTMLParser

ALLOWED = re.compile(r'(^|\.)ymlt\d*\.vip$')
UA = {'User-Agent': 'Mozilla/5.0'}
IMG_MAGIC = (b'\xff\xd8\xff', b'\x89PNG', b'GIF8', b'RIFF')


def allowed(url):
    p = urllib.parse.urlsplit(url)
    return p.scheme in ('http', 'https') and bool(ALLOWED.search(p.hostname or ''))


def fetch(url, referer=None):
    url = urllib.parse.quote(url, safe=':/?&=%#')
    headers = dict(UA, **({'Referer': referer} if referer else {}))
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return r.read()


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.text, self.links, self.imgs = '', [], [], []
        self.depth, self.skip, self.in_title = 0, 0, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self.in_title = True
        if tag in ('script', 'style', 'noscript'):
            self.skip += 1
        if tag == 'div':
            if self.depth:
                self.depth += 1
            elif 'entry-content' in (a.get('class') or '').split():
                self.depth = 1
        if not self.depth or self.skip:
            return
        if tag == 'img':
            src = a.get('data-src') or a.get('data-original') or a.get('src') or ''
            if src and not src.startswith('data:') and 'avatar' not in src:
                self.imgs.append(src)
        if tag == 'a' and a.get('href', '').startswith('http') and not re.search(r'/(tag|author)/', a['href']):
            self.links.append(a['href'])

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag in ('script', 'style', 'noscript'):
            self.skip -= 1
        if tag == 'div' and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        data = data.strip()
        if not data or self.skip:
            return
        if self.in_title:
            self.title += data
        if self.depth:
            self.text.append(data)


def candidates(src, page_url):
    """Ảnh trong bài hay trỏ về domain cũ (ymlt.vip) đã 404: thử domain của trang trước."""
    src = urllib.parse.urljoin(page_url, src)
    full = re.sub(r'-\d+x\d+(\.\w+)$', r'\1', src)
    host = urllib.parse.urlsplit(page_url).netloc
    out = []
    for u in (full, src):
        for v in (urllib.parse.urlunsplit(urllib.parse.urlsplit(u)._replace(netloc=host)), u):
            if v not in out and allowed(v):
                out.append(v)
    return out


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    url, out, slug = sys.argv[1:]
    if not allowed(url):
        sys.exit('Chỉ nhận link ymlt*.vip')
    if not re.fullmatch(r'[a-z0-9-]+', slug):
        sys.exit('Tên ngắn chỉ gồm a-z, 0-9, dấu -')
    if os.path.exists(out) and os.listdir(out):
        sys.exit('Thư mục ra phải trống: ' + out)
    magick = shutil.which('magick') or sys.exit('Thiếu ImageMagick (brew install imagemagick)')
    orig, web = os.path.join(out, 'original'), os.path.join(out, 'web')
    os.makedirs(orig)
    os.makedirs(web)

    page = Page()
    page.feed(fetch(url).decode('utf-8', 'replace'))
    images, failed, seen = [], [], set()
    for src in page.imgs:
        cands = candidates(src, url)
        key = cands[0] if cands else src
        if key in seen:
            continue
        seen.add(key)
        for c in cands:
            try:
                data = fetch(c, url)
            except Exception:
                continue
            if data.startswith(IMG_MAGIC):
                n = '%02d' % (len(images) + 1)
                ext = os.path.splitext(urllib.parse.urlsplit(c).path)[1].lower()
                if ext not in ('.jpg', '.jpeg', '.png', '.gif', '.webp'):
                    ext = '.jpg'
                raw = os.path.join(orig, n + ext)
                with open(raw, 'wb') as f:
                    f.write(data)
                dst = os.path.join(web, '%s-%s.webp' % (slug, n))
                subprocess.run([magick, raw + '[0]', '-auto-orient', '-strip', '-resize', '1280x1280>',
                                '-quality', '80', '-define', 'webp:method=6', dst], check=True)
                images.append({'source': c, 'web': os.path.abspath(dst),
                               'before': len(data), 'after': os.path.getsize(dst)})
                break
        else:
            failed.append(src)

    if images:
        rows = []
        for i in range(0, len(images), 3):
            row = [magick]
            for im in images[i:i + 3]:
                row += ['(', im['web'], '-resize', '460x300', '-background', 'white',
                        '-gravity', 'center', '-extent', '470x310', ')']
            path = os.path.join(out, '_row%02d.png' % i)
            subprocess.run(row + ['+append', path], check=True)
            rows.append(path)
        subprocess.run([magick] + rows + ['-background', 'white', '-append',
                        os.path.join(out, 'contact_sheet.jpg')], check=True)
        for r in rows:
            os.remove(r)

    with open(os.path.join(out, 'post.json'), 'w', encoding='utf-8') as f:
        json.dump({'url': url, 'title': page.title, 'text': page.text,
                   'links': page.links, 'images': images, 'failed': failed},
                  f, ensure_ascii=False, indent=1)
    print('title :', page.title)
    print('images: %d ok, %d failed, %d KB -> %d KB' % (
        len(images), len(failed), sum(i['before'] for i in images) // 1024,
        sum(i['after'] for i in images) // 1024))


if __name__ == '__main__':
    main()
