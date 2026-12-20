"""Make a single-file copy of a rea-video report.html (2026-12-19).
Usage: python3 single_file_report_20261219.py <out_dir> <dest.html> [note.html]

Every picture the report links to is shrunk (long side <= 1000 px, JPEG quality 58) and placed inside the
HTML as a data URI, and small audio clips are inlined too, so the one file opens anywhere, including a phone.
An optional note (an HTML fragment) is inserted at the top of the page.
"""
import base64, io, os, re, sys
from PIL import Image

out, dest = sys.argv[1], sys.argv[2]
note = open(sys.argv[3], encoding='utf-8').read() if len(sys.argv) > 3 else ''
h = open(os.path.join(out, 'report.html'), encoding='utf-8').read()
cache = {}


def data_uri(rel):
    if rel in cache:
        return cache[rel]
    p = os.path.join(out, rel)
    if not os.path.isfile(p):
        return None
    ext = rel.rsplit('.', 1)[-1].lower()
    if ext in ('jpg', 'jpeg', 'png'):
        im = Image.open(p)
        if ext == 'png' and im.mode in ('RGBA', 'LA', 'P'):
            buf = io.BytesIO(); im.thumbnail((1200, 1200)); im.save(buf, 'PNG'); mime = 'image/png'
        else:
            im = im.convert('RGB'); im.thumbnail((1000, 1000), Image.LANCZOS)
            buf = io.BytesIO(); im.save(buf, 'JPEG', quality=58); mime = 'image/jpeg'
        raw = buf.getvalue()
    elif ext in ('wav', 'mp3') and os.path.getsize(p) < 400_000:
        raw = open(p, 'rb').read(); mime = 'audio/wav' if ext == 'wav' else 'audio/mpeg'
    else:
        return None
    cache[rel] = 'data:%s;base64,%s' % (mime, base64.b64encode(raw).decode())
    return cache[rel]


def swap(m):
    uri = data_uri(m.group(2))
    return '%s="%s"' % (m.group(1), uri) if uri else m.group(0)


h = re.sub(r'\b(src|href)="([^"#:]+\.(?:jpg|jpeg|png|wav|mp3))"', swap, h)
# the report's own policy blocks nothing we add (no scripts), so it stays as it is
if note:
    h = h.replace('<body>', '<body>\n' + note, 1)
open(dest, 'w', encoding='utf-8').write(h)
left = sorted(set(re.findall(r'\b(?:src|href)="([^"#:]+\.[a-z0-9]{2,4})"', h)))
print('wrote %s  %.2f MB  inlined %d files  still linked: %s' % (dest, os.path.getsize(dest) / 1e6, len(cache), left[:8]))
