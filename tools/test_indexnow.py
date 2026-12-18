"""Unit checks for tools/indexnow.py (no network). Run: python3 tools/test_indexnow.py"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import indexnow as n
B = n.BASE
assert n.path_to_url('index.html') == B
assert n.path_to_url('en/guide/taxi/index.html') == B + 'en/guide/taxi/'
assert n.path_to_url('functions/api/report.js') is None
assert n.path_to_url('en/guide/taxi/index.html.bak') is None
assert n.url_to_path(B + 'ja/') == 'ja/index.html'
assert n.url_to_path(B) == 'index.html'
g = n.guides()
assert g and all('/guide/' in u for u in g) and len(g) == len(set(g)), g[:3]
assert n.manual(f'{B}en/\n\n{B}ja/') == [B + 'en/', B + 'ja/']
for bad in ('https://evil.example/', f'{B}en/\nhttp://wherebusan.pages.dev/', f'{B}en/?x=1', f'{B}api/report', f'{B}sitemap.xml', f'{B}en/#top', f'{B}en'):
    try:
        n.manual(bad); raise AssertionError('should reject ' + bad)
    except SystemExit:
        pass
for before in ('', '0' * 40, 'f' * 40):   # first push / unknown base: must fail, not report "no changes"
    try:
        n.changed(before, 'HEAD'); raise AssertionError('should fail for ' + before)
    except SystemExit as e:
        assert 'run this workflow by hand' in str(e) or 'mode=guides' in str(e)
r = subprocess.run(['git', 'rev-parse', '--verify', '-q', 'HEAD~1^{commit}'], capture_output=True, text=True)
if r.returncode == 0:  # CI checks out one commit; locally there is history
    head1 = r.stdout.strip()
    assert all(u.startswith(B) for u in n.changed(head1, 'HEAD'))
assert len(n.key()) == 32
# wait_live must check EVERY URL, not just the first (GPT repro: /en/ new, /ja/ still old -> must not send)
import hashlib
K = n.key()
pages = [B + 'en/', B + 'ja/']
new = {u: open(n.url_to_path(u), 'rb').read() for u in pages}
def server(state):
    def get(u):
        if u == f'{B}{K}.txt':
            return 200, K.encode()
        return state[u]
    return get
beacon = b'<script defer src="https://static.cloudflareinsights.com/beacon.min.js"></script>'
new = {u: b.replace(b'</body>', beacon + b'</body>') for u, b in new.items()}  # what Cloudflare actually serves
old_ja = n.MARK.sub(b'<meta name="wb-build" content="0000000000000000">', new[B + 'ja/'])
half = server({B + 'en/': (200, new[B + 'en/']), B + 'ja/': (200, old_ja)})
assert n.live_ok(K, n.expected(pages), half)[0] is False
try:
    n.wait_live(K, pages, tries=2, get=half, sleep=lambda s: None); raise AssertionError('must not succeed')
except SystemExit as e:
    assert 'nothing was sent' in str(e)
full = server({u: (200, new[u]) for u in pages})
assert n.live_ok(K, n.expected(pages), full) == (True, 'all live')
n.wait_live(K, pages, tries=1, get=full, sleep=lambda s: None)   # returns -> would send
gone = B + 'en/guide/removed-page/'
assert n.expected([gone])[gone] is None
assert n.live_ok(K, {gone: None}, server({gone: (200, b'still here')}))[0] is False
assert n.live_ok(K, {gone: None}, server({gone: (404, b'')}))[0] is True
nokey = lambda u: (404, b'') if u.endswith('.txt') else (200, b'')
assert n.live_ok(K, n.expected(pages), nokey) == (False, 'key file not live')
# changed(): a page whose only change is the wb-build tag must NOT be sent; real edits, new and removed pages must be
import tempfile
here = os.getcwd()
with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    git = lambda *a: subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *a], check=True, capture_output=True, text=True).stdout.strip()
    git('init', '-q')
    def write(p, body):
        os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
        open(p, 'w', encoding='utf-8').write(body)
    write('en/tag-only/index.html', '<html><head>\n<title>A</title></head></html>')
    write('en/edited/index.html', '<html><head>\n<title>B</title></head></html>')
    write('en/removed/index.html', '<html><head>\n<title>D</title></head></html>')
    git('add', '-A'); git('commit', '-qm', 'before')
    c1 = git('rev-parse', 'HEAD')
    mark = '<meta name="wb-build" content="0123456789abcdef">'
    write('en/tag-only/index.html', f'<html><head>{mark}\n<title>A</title></head></html>')
    write('en/edited/index.html', f'<html><head>{mark}\n<title>B changed</title></head></html>')
    write('en/added/index.html', f'<html><head>{mark}\n<title>C</title></head></html>')
    os.remove('en/removed/index.html')
    git('add', '-A'); git('commit', '-qm', 'after')
    got = set(n.changed(c1, 'HEAD'))
    os.chdir(here)
assert got == {B + 'en/edited/', B + 'en/added/', B + 'en/removed/'}, got
# a fingerprint change alone (content same, tag differs) is also not a change
assert n.strip_mark(b'<head><meta name="wb-build" content="aaaaaaaaaaaaaaaa">x') == n.strip_mark(b'<head><meta name="wb-build" content="bbbbbbbbbbbbbbbb">x')
print('indexnow tests ok')
