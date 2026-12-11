# Wherebusan

Busan public toilets near you — English · 繁體中文 · 日本語 · 한국어.

- `index.html` — the site (static, no build step). Map: MapLibre GL + OpenFreeMap tiles.
- `toilets.json` — `[lat, lng, name, type(0 공중/1 개방/2 간이/3 이동), hours, accessible, diaper, updated]`, from 부산광역시 공중화장실정보 (공공데이터포털), geocoded with VWorld.
- `data/` — source rows and geocoded addresses used to build `toilets.json`.

Deploy: Cloudflare Pages, build command none, output directory `/`.
