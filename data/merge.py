import json, re, sys

d = json.load(open('busan_toilets_k.json', encoding='utf-8'))
geo = {r['a']: (r['lat'], r['lng']) for r in json.load(open('geo.json', encoding='utf-8')) if r.get('lat')}
TYPE = {'공중화장실': 0, '개방화장실': 1, '간이화장실': 2, '이동화장실': 3}


def key(x):
    a = (x['road'] or x['jibun']).split(',')[0].split('(')[0].strip()
    return a.replace('부산광역시 ', '')


def hours(x):
    if x['hours'] == '상시' or '24시간' in (x['hoursDetail'] or ''):
        return '24'
    m = re.search(r'(\d{1,2}):?(\d{2})?\s*[~\-]\s*(\d{1,2}):?(\d{2})?', x['hoursDetail'] or '')
    if m:
        return f"{int(m[1]):02d}:{m[2] or '00'}-{int(m[3]):02d}:{m[4] or '00'}"
    return ''


out, miss, seen = [], 0, set()
for x in d:
    g = geo.get(key(x))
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
