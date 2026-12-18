"""Tell IndexNow (Bing, Yandex, …) which public pages changed. Run by .github/workflows/indexnow.yml.

Modes:
  changed  pages whose index.html changed between two commits (push to main). A missing/unknown base commit
           is an error, not "no changes" — use a manual run for the first time or after a force-push.
  guides   every guide URL in sitemap.xml (manual run, only when every guide really changed — IndexNow asks not to
           resubmit unchanged pages)
  urls     public page URLs given by hand, one per line (canonical paths only: no query, /api/ or files)

Before sending, waits (bounded) until production serves this commit: the key file must return the key, EVERY listed
page must carry the same wb-build fingerprint as the file in this checkout (Cloudflare's injected beacon is ignored), and a page that no longer exists must answer 404/410. A 200/202 reply means IndexNow
received and accepted the list — not that anything was indexed or will be cited.
"""
import hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request

HOST = 'wherebusan.pages.dev'
BASE = f'https://{HOST}/'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def key():
    ks = [f[:-4] for f in os.listdir('.') if re.fullmatch(r'[0-9a-f]{32}\.txt', f)]
    if len(ks) != 1:
        sys.exit(f'expected exactly one IndexNow key file, found {len(ks)}')
    return ks[0]


def path_to_url(p):
    """'en/guide/taxi/index.html' -> 'https://…/en/guide/taxi/'; 'index.html' -> 'https://…/'; others -> None."""
    if p == 'index.html':
        return BASE
    m = re.fullmatch(r'([a-z0-9/-]+/)index\.html', p)
    return BASE + m.group(1) if m else None


def url_to_path(u):
    rest = u[len(BASE):]
    return rest + 'index.html' if rest.endswith('/') or rest == '' else rest


def changed(before, after):
    if not before or set(before) == {'0'}:
        sys.exit('no base commit (first push or new branch): run this workflow by hand with mode=guides')
    if subprocess.run(['git', 'cat-file', '-e', before + '^{commit}'], capture_output=True).returncode != 0:
        sys.exit(f'base commit {before} not found (force-push?): run this workflow by hand')
    out = subprocess.run(['git', 'diff', '--name-only', before, after], capture_output=True, text=True, check=True).stdout
    urls = []
    for p in out.split():
        u = path_to_url(p)
        if not u:
            continue
        old, new = blob(before, p), blob(after, p)
        # 추가(old 없음)·삭제(new 없음)는 그대로, 둘 다 있으면 wb-build 지문을 뺀 본문이 같을 때(지문만 바뀐 페이지) 제외
        if old is not None and new is not None and strip_mark(old) == strip_mark(new):
            continue
        urls.append(u)
    return urls


def blob(commit, path):
    """File bytes at a commit, or None if the path does not exist there."""
    r = subprocess.run(['git', 'show', f'{commit}:{path}'], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def strip_mark(b):
    """Page bytes without the wb-build meta tag: a page whose only change is its fingerprint did not change."""
    return MARK.sub(b'', b)


def guides():
    sm = open('sitemap.xml', encoding='utf-8').read()
    return sorted(set(re.findall(r'<loc>(https://wherebusan\.pages\.dev/[a-z-]+/guide/[a-z0-9-]+/)</loc>', sm)))


PUBLIC = re.compile(r'https://wherebusan\.pages\.dev/(?:(?:en|zh-tw|ja|ko)/(?:[a-z0-9-]+/){0,2})?')


def manual(text):
    """Only canonical public page paths: no query, fragment, /api/ or files."""
    urls = [u.strip() for u in text.splitlines() if u.strip()]
    bad = [u for u in urls if not PUBLIC.fullmatch(u)]
    if bad:
        sys.exit(f'not a public page URL on this site: {bad[:3]}')
    return urls


def fetch(u):
    req = urllib.request.Request(u + f'?cb={time.time():.0f}', headers={'user-agent': 'wherebusan-indexnow-check'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b''


MARK = re.compile(rb'<meta name="wb-build" content="([0-9a-f]{16})">')


def expected(urls):
    """URL -> the page's wb-build fingerprint in this checkout (written by gen.py), or None for a removed page
    (must answer 404/410). Byte comparison can't work: Cloudflare injects its analytics beacon into served HTML."""
    out = {}
    for u in urls:
        p = url_to_path(u)
        if not os.path.exists(p):
            out[u] = None
            continue
        m = MARK.search(open(p, 'rb').read())
        if not m:
            sys.exit(f'{p} has no wb-build fingerprint (regenerate with tools/gen.py)')
        out[u] = m.group(1)
    return out


def live_ok(k, want, get=fetch):
    """True only if the key file and EVERY listed URL already match this commit."""
    ks, kb = get(f'{BASE}{k}.txt')
    if ks != 200 or kb.strip() != k.encode():
        return False, 'key file not live'
    for u, h in want.items():
        st, body = get(u)
        if h is None:
            if st not in (404, 410):
                return False, f'{u} should be gone, got {st}'
        elif st != 200 or (MARK.search(body) or [None, None])[1] != h:
            return False, f'{u} not updated yet ({st})'
    return True, 'all live'


def wait_live(k, urls, tries=30, gap=20, get=fetch, sleep=time.sleep):
    want = expected(urls)
    for i in range(tries):
        try:
            ok, why = live_ok(k, want, get)
        except (urllib.error.URLError, TimeoutError) as e:
            ok, why = False, str(e)
        print(f'check {i + 1}: {why}')
        if ok:
            return
        sleep(gap)
    sys.exit('production did not serve this commit in time; nothing was sent')


def send(k, urls):
    body = json.dumps({'host': HOST, 'key': k, 'keyLocation': f'{BASE}{k}.txt', 'urlList': urls[:10000]}).encode()
    req = urllib.request.Request(ENDPOINT, body, {'content-type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
        print(e.read()[:300])
    print(f'IndexNow HTTP {code} for {len(urls)} URLs (200/202 = received, not indexed)')
    if code not in (200, 202):
        sys.exit(1)


if __name__ == '__main__':
    mode = os.environ.get('MODE') or 'changed'
    if mode == 'changed':
        urls = changed(os.environ.get('BEFORE', ''), os.environ.get('AFTER', 'HEAD'))
    elif mode == 'guides':
        urls = guides()
    elif mode == 'urls':
        urls = manual(os.environ.get('URLS', ''))
    else:
        sys.exit(f'unknown mode {mode}')
    if not urls:
        print('no page changes in this push; nothing to send')
        sys.exit(0)
    print('\n'.join(urls))
    k = key()
    wait_live(k, urls)
    send(k, urls)
