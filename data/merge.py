import json, re, sys

d = json.load(open('busan_toilets_k.json', encoding='utf-8'))
geo = {r['a']: (r['lat'], r['lng']) for r in json.load(open('geo.json', encoding='utf-8')) if r.get('lat')}
# Rows the geocoder can't place. Terminal representative points, not exact toilet positions.
MANUAL = {
    '202433600000100098': (35.1734, 128.9468),  # 김해공항 국제선
    '202433600000100158': (35.1734, 128.9468),  # 김해국제공항 국제선청사(확충)
    '202633600000100018': (35.1734, 128.9468),  # 김해공항 국제선 주차타워
    '202433600000100178': (35.1795, 128.9384),  # 김해공항 국내선
    '202633600000100017': (35.1795, 128.9384),  # 김해공항 국내선 주차타워
}
TYPE = {'공중화장실': 0, '개방화장실': 1, '간이화장실': 2, '이동화장실': 3}


def clean(a):
    return (a or '').split(',')[0].split('(')[0].strip().replace('부산광역시 ', '')


def key(x):
    # A road address cut off at the district or street ("연제구", "새벽해안시장길") geocodes to one
    # shared point for every row, so fall back to the lot address, which always has a number.
    r = clean(x['road'])
    return r if re.search(r'\d', r) else clean(x['jibun'])


def hours(x):
    det = (x['hoursDetail'] or '').strip()
    if x['hours'] == '상시' or '24시간' in det or (det.startswith('상시') and '불가' not in det):
        return '24'
    if det.startswith('상시'):
        return ''  # "상시" with a closed window ("토23:00~일05:00 개방불가"): the times are the closure, not the opening
    m = re.search(r'(\d{1,2}):?(\d{2})?\s*[~\-∼～〜]\s*(\d{1,2}):?(\d{2})?', det)
    if m:
        return f"{int(m[1]):02d}:{m[2] or '00'}-{int(m[3]):02d}:{m[4] or '00'}"
    return ''


out, miss, seen = [], 0, set()
for x in d:
    g = MANUAL.get(x['id']) or geo.get(key(x))
    if not g:
        miss += 1
        continue
    lat, lng = round(g[0], 5), round(g[1], 5)
    sig = (lat, lng, x['name'])
    if sig in seen:
        continue
    seen.add(sig)
    out.append([lat, lng, x['name'], TYPE[x['type']], hours(x), int(bool(x['accessible'])), int(bool(x['diaper'])), x['updated'][:7]])

json.dump(out, open('toilets_compact.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('kept', len(out), 'missing coords', miss, file=sys.stderr)
