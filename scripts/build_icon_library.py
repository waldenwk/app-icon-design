#!/usr/bin/env python3
"""从 index.json 生成 catalog.md 和 viewer.html。"""
import json, os, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB  = os.path.join(BASE, 'references', 'icon-library')
INDEX = os.path.join(LIB, 'index.json')

def load():
    return json.load(open(INDEX, encoding='utf-8'))

def build_md(data):
    lines = [
        '# 主流 App 图标参考库',
        '',
        data['disclaimer'],
        '',
        f"> 来源：{data['source']}",
        '',
    ]
    for cat in data['categories']:
        lines.append(f"## {cat['name']}")
        lines.append('')
        lines.append('| 图标 | 名称 | 厂商 | App Store | 文件 |')
        lines.append('| --- | --- | --- | --- | --- |')
        for a in cat['apps']:
            if a.get('status') != 'ok':
                continue
            icon = f"![{a['name']}]({os.path.relpath(a['file'], LIB) if a.get('file') else ''})"
            link = f"[链接](https://apps.apple.com/app/id{a['trackId']})"
            lines.append(f"| {icon} | {a['name']} | {a.get('sellerName','')} | {link} | `{a['file']}` |")
        lines.append('')
    open(os.path.join(LIB, 'catalog.md'), 'w', encoding='utf-8').write('\n'.join(lines))

def build_html(data):
    cards = []
    for cat in data['categories']:
        items = []
        for a in cat['apps']:
            if a.get('status') != 'ok':
                continue
            items.append(f'''
        <figure class="card" data-name="{html.escape(a['name'])}">
          <img src="{os.path.relpath(a['file'], LIB)}" alt="{html.escape(a['name'])}" loading="lazy">
          <figcaption>
            <strong>{html.escape(a['name'])}</strong>
            <span>{html.escape(a.get('sellerName',''))}</span>
            <a href="https://apps.apple.com/app/id{a['trackId']}" target="_blank" rel="noopener">App Store ↗</a>
          </figcaption>
        </figure>''')
        cards.append(f'''
      <section>
        <h2>{html.escape(cat['name'])}</h2>
        <div class="grid">{''.join(items)}
        </div>
      </section>''')

    doc = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>主流 App 图标参考库</title>
<style>
  :root {{ color-scheme: light dark; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font: 15px/1.6 -apple-system, "PingFang SC", "Helvetica Neue", sans-serif;
         background:#f5f5f7; color:#1d1d1f; transition:.25s; }}
  body.dark {{ background:#1d1d1f; color:#f5f5f7; }}
  header {{ position:sticky; top:0; z-index:10; padding:16px 24px; display:flex; gap:12px; align-items:center;
            flex-wrap:wrap; backdrop-filter:saturate(180%) blur(20px);
            background:rgba(245,245,247,.8); border-bottom:1px solid rgba(0,0,0,.08); }}
  body.dark header {{ background:rgba(29,29,31,.8); border-color:rgba(255,255,255,.1); }}
  h1 {{ font-size:20px; margin:0; font-weight:700; }}
  .meta {{ font-size:12px; opacity:.6; }}
  .spacer {{ flex:1; }}
  button, select {{ font:inherit; padding:7px 14px; border-radius:8px; border:1px solid rgba(0,0,0,.15);
                   background:#fff; color:inherit; cursor:pointer; }}
  body.dark button, body.dark select {{ background:#2c2c2e; border-color:rgba(255,255,255,.2); }}
  input {{ font:inherit; padding:7px 12px; border-radius:8px; border:1px solid rgba(0,0,0,.15);
           background:#fff; color:inherit; width:220px; }}
  body.dark input {{ background:#2c2c2e; border-color:rgba(255,255,255,.2); }}
  main {{ max-width:1200px; margin:0 auto; padding:24px; }}
  section {{ margin-bottom:36px; }}
  h2 {{ font-size:15px; text-transform:uppercase; letter-spacing:.06em; opacity:.55; margin:0 0 14px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(140px,1fr)); gap:16px; }}
  .card {{ margin:0; padding:14px; border-radius:16px; background:rgba(128,128,128,.08);
           text-align:center; transition:.2s; }}
  .card:hover {{ transform:translateY(-3px); box-shadow:0 8px 24px rgba(0,0,0,.15); }}
  .card img {{ width:88px; height:88px; border-radius:20px; display:block; margin:0 auto 10px;
               box-shadow:0 2px 8px rgba(0,0,0,.12); }}
  .card figcaption {{ display:flex; flex-direction:column; gap:2px; }}
  .card strong {{ font-size:13px; }}
  .card span {{ font-size:11px; opacity:.55; }}
  .card a {{ font-size:11px; color:#007aff; text-decoration:none; }}
  body.dark .card a {{ color:#0a84ff; }}
  .hidden {{ display:none !important; }}
  footer {{ text-align:center; font-size:12px; opacity:.5; padding:24px; }}
</style>
</head>
<body>
<header>
  <h1>主流 App 图标参考库</h1>
  <span class="meta">{sum(len([a for a in c['apps'] if a.get('status')=='ok']) for c in data['categories'])} 个图标 · {len(data['categories'])} 个品类</span>
  <span class="spacer"></span>
  <input id="q" type="search" placeholder="搜索名称 / 厂商…">
  <select id="cat"><option value="">全部分类</option>{''.join(f'<option value="{c["key"]}">{html.escape(c["name"])}</option>' for c in data['categories'])}</select>
  <button id="theme">🌙 深色</button>
</header>
<main>{''.join(cards)}
</main>
<footer>{html.escape(data['disclaimer'])}</footer>
<script>
  const q = document.getElementById('q'), cat = document.getElementById('cat'), theme = document.getElementById('theme');
  q.addEventListener('input', filter); cat.addEventListener('change', filter);
  function filter() {{
    const kw = q.value.trim().toLowerCase(), ck = cat.value;
    document.querySelectorAll('section').forEach(sec => {{
      const okCat = !ck || sec.querySelector('h2').textContent === document.querySelector(`#cat option[value="${{ck}}"]`).textContent;
      let any = false;
      sec.querySelectorAll('.card').forEach(card => {{
        const hit = !kw || card.dataset.name.toLowerCase().includes(kw) ||
                    card.querySelector('span').textContent.toLowerCase().includes(kw);
        card.classList.toggle('hidden', !hit); any = any || hit;
      }});
      sec.classList.toggle('hidden', !okCat || !any);
    }});
  }}
  theme.addEventListener('click', () => {{
    const d = document.body.classList.toggle('dark');
    theme.textContent = d ? '☀️ 浅色' : '🌙 深色';
  }});
</script>
</body>
</html>'''
    open(os.path.join(LIB, 'viewer.html'), 'w', encoding='utf-8').write(doc)

if __name__ == '__main__':
    d = load()
    build_md(d); build_html(d)
    print('已生成 catalog.md 和 viewer.html')
