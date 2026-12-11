import base64, json, pathlib

D = pathlib.Path('/tmp/fe/tabler-icons-3.57.0/package/icons/outline')
ICONS = {'toilet': 'toilet-paper', 'bin': 'trash', 'food': 'bowl-chopsticks', 'transit': 'train',
         'pin': 'map-pin', 'camera': 'camera', 'coffee': 'coffee'}


def uri(name):
    svg = (D / f'{name}.svg').read_text().replace('currentColor', '#2f6bef')
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()


sets = {'D': {'i': {k: uri(v) for k, v in ICONS.items()}}}
toilets = pathlib.Path('data/toilets_compact.json').read_text(encoding='utf-8')
src = pathlib.Path('src.html').read_text(encoding='utf-8')
out = src.replace('__SETS__', json.dumps(sets)).replace('__TOILETS__', toilets)
pathlib.Path('index.html').write_text(out, encoding='utf-8')
print(len(out.encode()))
