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
for bad in ('https://evil.example/', f'{B}en/\nhttp://wherebusan.pages.dev/'):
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
print('indexnow tests ok')
