"""2026-12-08 FIT FOOD 100 スチームベジタブルを、カテゴリ一覧・ItemList・sitemap・トップ新着に登録する(一度だけ実行)。"""
import re, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
B = 'https://takuhaishoku-navi.net/'


def rd(p):
    return open(os.path.join(ROOT, p), encoding='utf8').read()


def wr(p, t):
    open(os.path.join(ROOT, p), 'w', encoding='utf8', newline='\n').write(t)


rows = {
    'frozen-meal/fit-food-100-vege': ('FIT FOOD 100 スチームベジタブル', '国産野菜7品目・約230g・100kcalの味付けなし蒸し野菜を冷凍で届ける定期便', '手間をかけずに野菜の一皿を足したい方'),
}
for path, (name, strength, who) in rows.items():
    cat, slug = path.split('/')
    f = cat + '/index.html'
    t = rd(f)
    assert slug not in t, f
    row = (f'          <tr class="clickable-row" onclick="location.href=\'{slug}/\'">\n'
           f'            <td>{name}</td>\n            <td>{strength}</td>\n            <td>{who}</td>\n'
           f'            <td><a href="{slug}/">記事を読む</a></td>\n          </tr>\n')
    i = t.index('</tbody>')
    i = t.rfind('\n', 0, i) + 1
    t = t[:i] + row + t[i:]
    m = list(re.finditer(r'    \{"@type": "ListItem", "position": (\d+), "url": "[^"]*"\}\n  \]', t))
    last = m[-1]
    n = int(last.group(1)) + 1
    seg = last.group(0)
    seg2 = seg.replace('}\n  ]', '},\n' + f'    {{"@type": "ListItem", "position": {n}, "url": "{B}{cat}/{slug}/"}}\n  ]')
    t = t.replace(seg, seg2, 1)
    wr(f, t)

t = rd('sitemap.xml')
add = ''.join(f'  <url><loc>{B}{p}/</loc><lastmod>2026-12-08</lastmod></url>\n' for p in rows)
i = t.index(f'  <url><loc>{B}about/</loc>')
wr('sitemap.xml', t[:i] + add + t[i:])

chips = {'frozen-meal': '冷凍宅配弁当'}
desc = {'frozen-meal/fit-food-100-vege': '国産の蒸し野菜7品目を冷凍庫にストックして、温めるだけで足せる定期便の料金と条件をまとめました。'}
ttl = {'frozen-meal/fit-food-100-vege': 'FIT FOOD 100 スチームベジタブルの評判・口コミ'}
t = rd('index.html')
li = ''.join(f'      <li><span class="cat">{chips[p.split("/")[0]]}</span><a href="{p}/">{ttl[p]}</a><p>{desc[p]}</p></li>' + chr(10) for p in rows)
a = t.index('<ul class="new-list">') + len('<ul class="new-list">' + chr(10))
wr('index.html', t[:a] + li + t[a:])
print('registered', len(rows))
