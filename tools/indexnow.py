"""Tell IndexNow (Bing, Yandex, …) which public pages changed. Run by .github/workflows/indexnow.yml.

Modes:
  changed  pages whose index.html changed between two commits (push to main). A missing/unknown base commit
           is an error, not "no changes" — use a manual run for the first time or after a force-push.
  guides   every guide URL in sitemap.xml (manual run; e.g. the first time, so earlier guides are not missed)
  urls     URLs given by hand, one per line, all on this site

Before sending, waits (bounded) until production serves this commit: the key file must return the key, and the
first page in the list must be byte-identical to the file in this checkout. A 200/202 reply means IndexNow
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
    return [u for u in map(path_to_url, out.split()) if u]


def guides():
    sm = open('sitemap.xml', encoding='utf-8').read()
    return sorted(set(re.findall(r'<loc>(https://wherebusan\.pages\.dev/[a-z-]+/guide/[a-z0-9-]+/)</loc>', sm)))


def manual(text):
    urls = [u.strip() for u in text.splitlines() if u.strip()]
    bad = [u for u in urls if not u.startswith(BASE)]
    if bad:
        sys.exit(f'not on this site: {bad[:3]}')
    return urls


def fetch(u):
    req = urllib.request.Request(u + ('&' if '?' in u else '?') + f'cb={time.time():.0f}', headers={'user-agent': 'wherebusan-indexnow-check'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read()


def wait_live(k, urls, tries=30, gap=20):
    want_key = k.encode()
    page = urls[0]
    local = url_to_path(page)
    want = hashlib.sha256(open(local, 'rb').read()).hexdigest() if os.path.exists(local) else None
    for i in range(tries):
        try:
            ks, kb = fetch(f'{BASE}{k}.txt')
            ps, pb = fetch(page)
            ok_key = ks == 200 and kb.strip() == want_key
            ok_page = ps == 200 and (want is None or hashlib.sha256(pb).hexdigest() == want)
            print(f'check {i + 1}: key {"ok" if ok_key else ks} · {page} {"ok" if ok_page else "not yet"}')
            if ok_key and ok_page:
                return
        except (urllib.error.URLError, TimeoutError) as e:
            print(f'check {i + 1}: {e}')
        time.sleep(gap)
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
