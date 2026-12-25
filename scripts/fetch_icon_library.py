#!/usr/bin/env python3
"""抓取/更新图标库。数据源：Apple App Store (iTunes Search API)。
用法：python3 fetch_icon_library.py [--slug xxx] [...]
"""
import json, os, shutil, subprocess, sys, time, urllib.parse, urllib.request

BASE  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB   = os.path.join(BASE, 'references', 'icon-library')
INDEX = os.path.join(LIB, 'index.json')
RAW   = '/tmp/icon_raw'
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

# 易错配的 App：用 bundleId 精确查询（country: cn/us）
BUNDLE_OVERRIDE = {
    'chatgpt':       ('com.openai.chat', 'us'),
    'toutiao':       ('com.ss.iphone.article.News', 'cn'),
    'zhihu':         ('com.zhihu.ios', 'cn'),
    'tencent-video': ('com.tencent.qqlivei18n.us', 'us'),
    'didi':          ('com.xiaojukeji.didi', 'cn'),
    'beike':         ('com.lianjia.beike', 'cn'),
    'boqii':         ('com.boqii.BoqiiMallPro', 'cn'),
    'liulishuo':     ('com.liulishuo.engzo2', 'cn'),
    'imtoken':       ('im.token.app', 'us'),
    'cudi':          ('com.cotticoffee.cotticlient', 'cn'),
    'textastic':     ('com.textasticapp.textastic-universal', 'us'),
    'working-copy':  ('com.appliedphasor.working-copy', 'us'),
    'koder':         ('com.remuzlab.koder', 'us'),
    'pinterest':     ('pinterest', 'us'),
}

def _get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)

def lookup_bundle(bundle_id, country):
    d = _get(f'https://itunes.apple.com/lookup?bundleId={bundle_id}&country={country}&media=software')
    return d['results'][0] if d.get('results') else None

def search(term, country):
    q = urllib.parse.urlencode({'term': term, 'country': country, 'media': 'software', 'limit': 8})
    return _get('https://itunes.apple.com/search?' + q).get('results', [])

def search_retry(term, country, tries=3):
    for i in range(tries):
        try:
            return search(term, country)
        except Exception as e:
            if '429' in str(e) and i < tries - 1:
                time.sleep(2 + i * 2)
                continue
            raise

def score(it, term, vendor):
    tn = (it.get('trackName') or '').lower(); sn = (it.get('sellerName') or '').lower()
    t = term.lower(); v = vendor.lower(); s = 0
    if tn == t: s += 100
    elif t in tn: s += 60
    if v and v in sn: s += 40
    if it.get('artworkUrl512'): s += 10
    return s

def fetch_app(app):
    if app['slug'] in BUNDLE_OVERRIDE:
        bid, country = BUNDLE_OVERRIDE[app['slug']]
        it = lookup_bundle(bid, country)
        if it: return it, country
    countries = [app['country']] if app.get('country') else ['cn', 'us']
    for country in countries:
        try:
            results = search_retry(app['search'], country)
        except Exception:
            continue
        if results:
            best = max(results, key=lambda x: score(x, app['search'], app.get('vendor', '')))
            if best.get('artworkUrl512'):
                return best, country
    return None, None

def download(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r, open(path, 'wb') as f:
        shutil.copyfileobj(r, f)

def main():
    os.makedirs(RAW, exist_ok=True)
    argv = sys.argv[1:]
    only_new = '--new' in argv
    only = set(a for a in argv if not a.startswith('-'))
    data = json.load(open(INDEX, encoding='utf-8'))
    total = ok = 0
    for cat in data['categories']:
        os.makedirs(os.path.join(LIB, cat['key']), exist_ok=True)
        for app in cat['apps']:
            if only and app['slug'] not in only:
                continue
            if only_new and app.get('status') == 'ok':
                continue
            total += 1
            print(f"[{app['slug']}] ...", end=' ', flush=True)
            try:
                it, country = fetch_app(app)
                if not it:
                    print('未找到'); continue
                raw = os.path.join(RAW, app['slug'] + '.img')
                download(it['artworkUrl512'], raw)
                out = os.path.join(LIB, cat['key'], app['slug'] + '.png')
                subprocess.run(['sips', '-s', 'format', 'png', '-Z', '180', raw, '--out', out],
                               check=True, capture_output=True)
                app.update({'status': 'ok', 'trackName': it.get('trackName'),
                            'sellerName': it.get('sellerName'), 'trackId': it.get('trackId'),
                            'country': country, 'sourceUrl': it.get('artworkUrl512'),
                            'file': f'references/icon-library/{cat["key"]}/{app["slug"]}.png'})
                app.pop('error', None)
                print(f"OK {it.get('trackName')} / {it.get('sellerName')}")
                ok += 1
            except Exception as e:
                print(f'失败: {e}'); app['status'] = 'error'; app['error'] = str(e)
            time.sleep(0.4)
    json.dump(data, open(INDEX, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'\n完成: {ok}/{total}')

if __name__ == '__main__':
    main()
