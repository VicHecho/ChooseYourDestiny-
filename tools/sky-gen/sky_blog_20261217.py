# THE SKY -> News blog article (same layout as the Dec 12 article). 2026-12-17
# Usage: python3 sky_blog_20261217.py <YYYY-MM-DD> <cdn_v> [earthy line] > article.json
# Slides must already be in Shopify Files as the-sky-<yyyymmdd>-0N.png (cdn_v = their ?v= value).
import json, re, sys, html, datetime
D = sys.argv[1]; V = sys.argv[2]; EARTHY = sys.argv[3] if len(sys.argv) > 3 else ''
ds = D.replace('-', '')
R = '/home/claude/chooseyourdestiny-/the-sky/%s/' % D
J = json.load(open(R + 'the-sky-%s.json' % ds, encoding='utf-8'))
md = open(R + 'the-sky-%s-posts.md' % ds, encoding='utf-8').read()
fb = re.search(r'^#+ Facebook.*?\n(.*?)\nFirst comment:', md, re.S | re.M).group(1).strip().replace(" Swipe for today's sky.", '')
S = J['slides']
e = lambda s: html.escape(s, quote=False)
cdn = lambda i: 'https://cdn.shopify.com/s/files/1/0664/8178/2959/files/the-sky-%s-0%d.png?v=%s' % (ds, i, V)
dt = datetime.date.fromisoformat(D)
cover = S[0]
ttl = ' '.join(cover['title']).title().replace("'S", "'s")
title = 'The Sky · %s · %s' % (dt.strftime('%b %-d'), ttl)
img = lambda i, alt: '<p><img src="%s" alt="%s"></p>' % (cdn(i), e(alt).replace('"', '&quot;'))
out = [img(1, 'The Sky, %s: %s' % (dt.strftime('%b %-d'), ttl))]
g = S[1]
out.append('<h2>Today\'s sky · %s</h2>\n<ul>' % dt.strftime('%A, %B %-d, %Y'))
for k, a, b in g['rows']:
    out.append('<li><strong>%s:</strong> %s · %s</li>' % (e(k.title()), e(a), e(b)))
out.append('</ul>')
out.append(img(2, "Today's sky, %s" % dt.strftime('%b %-d')))
srcs = []
for i, s in enumerate(S[2:5], start=3):
    out.append('<h2>%s: %s</h2>' % (e(s['title'].capitalize().replace('book', 'book')), e(s['head'].rstrip('.'))))
    for p in s['body']:
        out.append('<p>%s</p>' % e(p))
    out.append(img(i, '%s: %s' % (s['title'].capitalize(), s['head'].rstrip('.'))))
    if s.get('source'): srcs.append(s['source'])
c = S[5]
more = c.get('more', [])
items = ['<em>%s</em>, <em>%s</em> (%s)' % (e(c['sub'][0]), e(' '.join(c['title']).title()), e(c['sub'][1]))]
if EARTHY: items.insert(0, EARTHY)
if len(more) >= 2: items.append('<em>%s</em>: %s' % (e(more[0]), e(more[1])))
out.append('<h2>Out today</h2>')
out.append('<p>' + '. '.join(items) + '. Our 8-hour sleep subliminal, <em>A New Door</em>, is <a href="https://youtu.be/1hP7xodi0R4">on YouTube</a>.</p>')
out.append(img(6, 'Out today: ' + ' '.join(c['title']).title()))
uniq = []
for s in srcs:
    for part in s.split(' · '):
        if part not in uniq and part != 'Medical astrology': uniq.append(part)
out.append('<p><small>Sources: %s.</small></p>' % e(' · '.join(uniq)))
art = {'blogId': 'gid://shopify/Blog/89042452655', 'title': title, 'handle': 'the-sky-%s-%s' % (D, re.sub(r'[^a-z0-9]+', '-', ttl.lower()).strip('-')),
       'author': {'name': 'Choose Your Destiny'}, 'body': '\n'.join(out), 'summary': '<p>%s</p>' % e(fb),
       'tags': ['astrology', 'the sky', 'agrippa', 'medical astrology'], 'isPublished': True, 'publishDate': '%sT14:30:00Z' % D,
       'image': {'url': cdn(1).replace('.png', '.png'), 'altText': 'The Sky, %s: %s' % (dt.strftime('%b %-d'), ttl)}}
print(json.dumps(art, ensure_ascii=False))
