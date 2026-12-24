# Local D1 rehearsal for identifier v1 (PR #57): wrangler pages dev + local D1 seeded with the old layout and synthetic rows.
# Usage: in a scratch copy with wrangler.toml (local D1 binding DB) and .dev.vars (test-only WB_ID_KEY, MIGRATE_TOKEN, MAINT_TOKEN),
# seed the old schema, run `wrangler pages dev public --port 8788`, then `python3 rehearse_ident_local.py`. Never point it at production.
import json, urllib.request, subprocess, uuid, sys
B='http://127.0.0.1:8788'
V=dict(l.strip().split('=',1) for l in open('.dev.vars') if '=' in l)
A,Bip,C='203.0.113.7','198.51.100.20','192.0.2.99'
def req(path, method='GET', ip=None, body=None, headers=None, form=None):
    h={'Host':'wherebusan.com'}
    if ip: h['cf-connecting-ip']=ip
    data=None
    if body is not None: data=json.dumps(body).encode(); h['content-type']='application/json'
    if form:
        bd='----x'+uuid.uuid4().hex; parts=[]
        for k,v in form.items():
            if k=='photo': parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="photo"; filename="p.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode()+b'\xff'*3000+b'\r\n')
            else: parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        data=b''.join(parts)+f'--{bd}--\r\n'.encode(); h['content-type']='multipart/form-data; boundary='+bd
    h.update(headers or {})
    r=urllib.request.Request(B+path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(r) as x: return x.status, json.loads(x.read() or b'null')
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or b'null')
def sql(q):
    out=subprocess.run(['npx','wrangler','d1','execute','wb-rehearsal','--local','--json','--command',q],capture_output=True,text=True,env={**__import__('os').environ,'WRANGLER_SEND_METRICS':'false'})
    return json.loads(out.stdout)[0]['results']
res=[]
def chk(name, cond, got=''):
    res.append((name, bool(cond), got)); print(('OK  ' if cond else 'FAIL'), name, got if not cond else '')
s,j=req('/api/vote','POST',C,{'id':1,'v':1}); chk('전환 전 쓰기 503', s==503, (s,j))
s,j=req('/api/spots'); chk('전환 전 읽기 정상', s==200 and len(j)==2, (s,len(j) if isinstance(j,list) else j))
s,j=req('/api/ident-migrate','POST'); chk('토큰 없이 전환 거부', s==403, s)
s,j=req('/api/ident-migrate','POST',headers={'x-migrate-token':V['MAINT_TOKEN']}); chk('정리 토큰으로 전환 거부', s==403, s)
s,j=req('/api/ident-migrate','POST',headers={'x-migrate-token':V['MIGRATE_TOKEN']}); chk('전환 성공', s==200 and j.get('ok'), (s,j)); print('  counts', j)
s,j=req('/api/ident-migrate','POST',headers={'x-migrate-token':V['MIGRATE_TOKEN']}); chk('재실행 409', s==409, (s,j))
for t in ['spots','votes','tags','subs','contacts']:
    cols=[r['name'] for r in sql(f'PRAGMA table_info({t})')]; chk(f'{t}: who 컬럼 없음', 'who' not in cols, cols)
idx=[r['name'] for r in sql("SELECT name FROM sqlite_master WHERE type='index'")]; chk('인덱스 spots_rl·tags_rl, *_who 없음', 'spots_rl' in idx and 'tags_rl' in idx and not any(n.endswith('_who') for n in idx), idx)
y=lambda: sql('SELECT yes FROM spots WHERE id=1')[0]['yes']
s,j=req('/api/vote','POST',Bip,{'id':1,'v':1}); chk('기존 투표자 재투표 무시', s==200 and y()==1, (s,j,y()))
s,j=req('/api/vote','POST',A,{'id':1,'v':1}); chk('기존 제보자 자기 투표 금지', j.get('own') is True, j)
s,j=req('/api/vote','POST',C,{'id':1,'v':1}); req('/api/vote','POST',C,{'id':1,'v':1}); chk('새 방문자 1회만', y()==2, y())
s,j=req('/api/tags','POST',A,{'p':'p1','paper':0}); r=sql("SELECT v FROM tags WHERE pid='p1' AND k='paper'"); chk('기존 태그 덮어쓰기', s==200 and [x['v'] for x in r]==[0], r)
s,j=req('/api/spots','POST',A,form={'type':'toilet','lat':'35.2','lng':'129.2','photo':1}); chk('3일 된 대기 제보 재인식', j.get('id')==2 and j.get('own'), (s,j))
s,j=req('/api/spots','POST',C,form={'type':'toilet','lat':'35.3','lng':'129.0','photo':1}); chk('새 제보 → 검수 대기', s==200 and sql(f"SELECT ok FROM spots WHERE id={j.get('id',0)}")[0]['ok']==0, (s,j))
s,j=req('/api/contact','POST',A,{'msg':'hello again'}); chk('문의 한도 전환 전후 이어짐(429)', s==429, (s,j))
s,j=req('/api/notify','POST',Bip,{'email':'b@example.com','lang':'en','topic':'shop'}); chk('알림 신청 정상', s==200, (s,j))
s,j=req('/api/vote','POST',None,{'id':1,'v':1}); chk('IP 헤더 없으면 400', s==400, s)
s,j=req('/api/maint'); chk('GET maint = v1', j=={'ident':'v1'}, j)
s,j=req('/api/maint','POST',headers={'x-maint-token':'wrong'*8}); chk('정리 틀린 토큰 403', s==403, s)
s,j=req('/api/maint','POST',headers={'x-maint-token':V['MAINT_TOKEN']}); chk('정리 실행 200', s==200, (s,j))
dump=json.dumps([sql(f'SELECT * FROM {t}') for t in ['spots','votes','tags','subs','contacts','kv']])
import hashlib
for ip in (A,Bip,C):
    chk(f'DB에 IP·옛 digest 없음 ({ip})', ip not in dump and hashlib.sha256((ip+'|wherebusan').encode()).hexdigest()[:24] not in dump)
s,j=req('/api/spots'); chk('공개 목록 정상', s==200 and {x['id'] for x in j}=={1,3}, j)
print('\nPASS', sum(1 for r in res if r[1]), '/', len(res))
