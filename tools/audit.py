"""Data/site audit checks for CI (see REVIEW.md layer 1).

Run from the repo root:  python3 tools/audit.py
Exits non-zero when a check fails. Known, accepted issues are warnings.
"""
import ast
import collections
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, warnings = [], []


def clean(a):
    return (a or '').split(',')[0].split('(')[0].strip().replace('부산광역시 ', '')


def key(x):  # same rule as data/merge.py
    r = clean(x['road'])
    return r if re.search(r'\d', r) else clean(x['jibun'])


src = json.load(open(ROOT / 'data/busan_toilets_k.json', encoding='utf-8'))
geo = {r['a']: (r['lat'], r['lng']) for r in json.load(open(ROOT / 'data/geo.json', encoding='utf-8')) if r.get('lat')}
site = json.load(open(ROOT / 'toilets.json', encoding='utf-8'))

# Manual terminal points live in merge.py; read them without running it.
manual = {}
for node in ast.parse(open(ROOT / 'data/merge.py', encoding='utf-8').read()).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'MANUAL':
        manual = ast.literal_eval(node.value)

kept, dropped, seen = [], [], set()
for x in src:
    g = manual.get(x['id']) or geo.get(key(x))
    if not g:
        dropped.append(x)
        continue
    lat, lng = round(g[0], 5), round(g[1], 5)
    if (lat, lng, x['name']) in seen:
        continue
    seen.add((lat, lng, x['name']))
    kept.append((lat, lng, x))

# 1. Displayed count matches source minus unresolved minus duplicates.
if len(site) != len(kept):
    errors.append(f'toilets.json has {len(site)} rows, source/geo imply {len(kept)}')
if len(site) < 2500:
    errors.append(f'only {len(site)} toilets shown but copy claims 2,500+')

# 2. unresolved.csv lists exactly the rows dropped for missing coordinates.
unres = list(csv.DictReader(open(ROOT / 'data/unresolved.csv', encoding='utf-8-sig')))
if {r['id'] for r in unres} != {x['id'] for x in dropped}:
    errors.append(f'unresolved.csv has {len(unres)} rows, actual dropped rows {len(dropped)} (ids differ)')

# 3. No kept row geocoded from an address without a number (district/street
#    only addresses cluster every row on one shared point).
coarse = [x['name'] for _, _, x in kept if not re.search(r'\d', key(x))]
if coarse:
    errors.append(f'{len(coarse)} rows geocoded from a numberless address: {coarse[:5]}')

# 4. Coordinate clusters: different districts on one point is an error;
#    different addresses in one district (station/underground mall
#    representative points) is a known warning.
groups = collections.defaultdict(list)
for lat, lng, x in kept:
    groups[(lat, lng)].append(x)
multi = 0
for (lat, lng), rows in groups.items():
    addrs = {re.sub(r'\s+', '', key(x)) for x in rows}
    if len(rows) > 1 and len(addrs) > 1:
        multi += 1
        districts = {re.sub(r'부산광역\s*시?', '', key(x)).split()[0] for x in rows}
        if len(districts) > 1:
            errors.append(f'coord {lat},{lng} mixes districts {districts}: {[x["name"] for x in rows][:5]}')
if multi:
    warnings.append(f'{multi} coord groups share a point across different addresses (known: station/mall points)')

# 5. Hours: parseable source detail must not end up empty on the site, site
#    format must be valid, and a closed window must not become opening hours.
# Match by (lat, lng, name): the same name is used by different places
# (e.g. two '대흥주유소'), so a name-only lookup can compare the wrong row.
site_by_point = {(s[0], s[1], s[2]): s[4] for s in site}
for lat, lng, x in kept:
    det = (x['hoursDetail'] or '').strip()
    shown = site_by_point.get((lat, lng, x['name']), '')
    parseable = det.startswith('상시') and '불가' not in det or re.search(r'\d{1,2}:\d{2}\s*[~\-∼～〜]\s*\d{1,2}:\d{2}', det)
    if parseable and not shown and '불가' not in det and '미개방' not in det:
        errors.append(f'hours parseable but empty on site: {x["name"]} ({det})')
    if '개방불가' in det and shown and shown != '24':
        m = re.search(r'(\d{1,2}):(\d{2})\s*[~\-∼～〜]\s*(\d{1,2}):(\d{2})', det)
        if m and shown == f'{int(m[1]):02d}:{m[2]}-{int(m[3]):02d}:{m[4]}':
            errors.append(f'closed window shown as opening hours: {x["name"]} ({det} -> {shown})')
for s in site:
    if s[4] and s[4] != '24' and not re.fullmatch(r'\d{2}:\d{2}-\d{2}:\d{2}', s[4]):
        errors.append(f'invalid hours format: {s[2]} ({s[4]})')
    if not (34.85 < s[0] < 35.45 and 128.7 < s[1] < 129.35):
        errors.append(f'coord outside Busan: {s[2]} ({s[0]},{s[1]})')

# 5b. Dated rows (#50): hidden in the browser at their Korea-time end; 3 days later they must be out of the HTML too.
import datetime as _dt
_today = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).date()
for p in ROOT.rglob('index.html'):
    if '.git' in p.parts or 'tools' in p.parts:
        continue
    for until in set(re.findall(r'data-until="(\d{4}-\d\d-\d\d)', p.read_text(encoding='utf-8', errors='ignore'))):
        if _dt.date.fromisoformat(until) + _dt.timedelta(days=3) <= _today:
            errors.append(f'{p.relative_to(ROOT)}: dated row ended {until}, remove it from tools/winter.py')

# 6. Internal links and sitemap targets exist.
for p in ROOT.rglob('*.html'):
    if '.git' in p.parts or 'tools' in p.parts:
        continue
    for href in re.findall(r'href="(/[^"#]*)"', p.read_text(encoding='utf-8', errors='ignore')):
        if '${' in href:
            continue
        f = ROOT / href.split('?')[0].lstrip('/')
        if href != '/' and not (f.is_file() or (f / 'index.html').is_file()):
            errors.append(f'broken internal link {href} in {p.relative_to(ROOT)}')
_sm = open(ROOT / 'sitemap.xml', encoding='utf-8').read()
_locs = re.findall(r'<loc>([^<]*)</loc>', _sm)
if not _locs or any(not u.startswith('https://wherebusan.com/') for u in _locs):
    errors.append('sitemap.xml must list only https://wherebusan.com/ URLs')
for url in (u[len('https://wherebusan.com'):] for u in _locs):
    if url != '/' and not (ROOT / url.lstrip('/') / 'index.html').is_file():
        errors.append(f'sitemap target missing: {url}')
# Domain move (2026-12-21): no generated public file may still name the old host.
for p in [*ROOT.glob('**/*.html'), ROOT / 'sitemap.xml', ROOT / 'sitemap.txt', ROOT / 'robots.txt', ROOT / 'llms.txt']:
    if '.git' in p.parts or 'tools' in p.parts or 'vendor' in p.parts:
        continue
    if 'wherebusan.pages.dev' in p.read_text(encoding='utf-8', errors='ignore'):
        errors.append(f'old host wherebusan.pages.dev still in {p.relative_to(ROOT)}')

# 7. Guide FAQ (#29): the on-page questions and answers match the FAQPage JSON-LD, guides without an FAQ
#    have no FAQPage, in-text guide links point to the same language, and every language links the same guides.
import html as _html
faq_links = collections.defaultdict(dict)
for p in sorted(ROOT.glob('*/guide/*/index.html')):
    lang, slug = p.parts[-4], p.parts[-2]
    h = p.read_text(encoding='utf-8')
    lds = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)]
    lds = [y for x in lds for y in (x if isinstance(x, list) else [x])]
    faq = [x for x in lds if x.get('@type') == 'FAQPage']
    m = re.search(r'<div class="list" id="faq">.*?<div class="rows guide">(.*?)</div></div>', h)
    shown = [(_html.unescape(q), _html.unescape(re.sub(r'<[^>]+>', '', a))) for q, a in re.findall(r'<b>(.*?)</b><small>(.*?)</small>', m[1])] if m else []
    if bool(faq) != bool(shown):
        errors.append(f'{p.relative_to(ROOT)}: FAQ section and FAQPage disagree')
    elif faq:
        ld = [(q['name'], q['acceptedAnswer']['text']) for q in faq[0]['mainEntity']]
        if ld != shown:
            errors.append(f'{p.relative_to(ROOT)}: FAQPage text differs from the page')
    if re.search(r'\[\[[a-z0-9-]+(#[a-z0-9-]+)?\|', h):
        errors.append(f'{p.relative_to(ROOT)}: unrendered [[link]] markup')
    links = re.findall(r'<small>[^<]*?<a href="/([^/"]+)/guide/([^/"]+)/">', h)
    if any(lg != lang for lg, _ in links):
        errors.append(f'{p.relative_to(ROOT)}: in-text guide link to another language')
    faq_links[slug][lang] = sorted(g for _, g in links)
for slug, by in faq_links.items():
    if len({tuple(v) for v in by.values()}) > 1:
        errors.append(f'guide {slug}: in-text links differ between languages {by}')

for w in warnings:
    print(f'warning: {w}')
print(f'audit: {len(site)} shown, {len(dropped)} unresolved, {sum(1 for s in site if not s[4])} without hours')
if errors:
    for e in errors[:30]:
        print(f'::error::{e}')
    sys.exit(1)
print('audit: all checks passed')
