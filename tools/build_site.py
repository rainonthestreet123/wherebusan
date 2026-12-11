import json, pathlib, sys
sys.path.insert(0,'.')
src=pathlib.Path('site_src.html').read_text(encoding='utf-8')
exec(compile(pathlib.Path('build.py').read_text().split("toilets =")[0],'b','exec'))
out=src.replace('__SETS__',json.dumps(sets))
pathlib.Path('site/index.html').write_text(out,encoding='utf-8')
print(len(out.encode()))
