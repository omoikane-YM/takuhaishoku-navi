"""2026-12-24 「離乳食宅配」カテゴリを「子育て・キッズ」に改称し(URLは /baby-food/ のまま)、ママラク便＋を登録する(一度だけ実行)。"""
import os, re, glob
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
B = 'https://takuhaishoku-navi.net/'
OLD, NEW = '離乳食宅配', '子育て・キッズ'

def rd(p): return open(os.path.join(ROOT, p), encoding='utf8').read()
def wr(p, t): open(os.path.join(ROOT, p), 'w', encoding='utf8', newline='\n').write(t)

# 1) 全ページのカテゴリ表記を改称
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf8').read()
    t = s.replace('>' + OLD + '<', '>' + NEW + '<').replace('&gt; ' + OLD + '</p>', '&gt; ' + NEW + '</p>').replace('"name": "' + OLD + '"', '"name": "' + NEW + '"')
    if t != s:
        open(f, 'w', encoding='utf8', newline='\n').write(t); n += 1
print('renamed in', n, 'files')

# 2) カテゴリ一覧ページ
f = 'baby-food/index.html'
t = rd(f)
def rep(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)
TITLE_OLD = '離乳食宅配おすすめ比較【2026年版】｜選び方と特徴まとめ'
TITLE_NEW = '離乳食・幼児食・子育て宅配おすすめ比較【2026年版】｜選び方と特徴まとめ'
rep('<title>' + TITLE_OLD + '｜宅配食ナビ</title>', '<title>' + TITLE_NEW + '｜宅配食ナビ</title>')
rep('<meta property="og:title" content="' + TITLE_OLD + '">', '<meta property="og:title" content="' + TITLE_NEW + '">')
DESC_OLD = 'ファーストスプーン・モグモなど、離乳食期に役立つ宅配サービスを比較。選び方3つのポイントとよくある質問もまとめて紹介します。'
DESC_NEW = 'ファーストスプーン・モグモ・ママラク便＋など、離乳食・幼児食・子育て家庭の買い物に役立つ宅配サービスを比較。選び方3つのポイントとよくある質問もまとめて紹介します。'
assert t.count(DESC_OLD) == 2
t = t.replace(DESC_OLD, DESC_NEW)
rep('<h1>🍼 離乳食宅配おすすめ比較｜選び方と特徴まとめ</h1>', '<h1>🍼 離乳食・幼児食・子育て宅配おすすめ比較｜選び方と特徴まとめ</h1>')
rep('<p>裏ごし・刻みの手間を省いて、栄養バランスの取れた離乳食を。選び方のポイントと、月齢別・段階別に選べる離乳食宅配サービスをまとめています。</p>',
    '<p>離乳食・幼児食から、ベビー用品と食品・日用品のまとめ買いまで。赤ちゃんから中学生までの子育て家庭に役立つ宅配サービスを、選び方のポイントとあわせてまとめています。</p>')
rep('<li><a href="#about">離乳食宅配とは</a></li>', '<li><a href="#about">子育て・キッズ向け宅配とは</a></li>')
rep('<li><a href="#services">離乳食宅配比較表</a></li>', '<li><a href="#services">子育て・キッズ向け宅配 比較表</a></li>')
rep('<h2>離乳食宅配とは</h2>\n    <p>月齢に合わせた固さ・食材で作られた離乳食を、冷凍・冷蔵で自宅に届けてくれるサービスです。</p>',
    '<h2>子育て・キッズ向け宅配とは</h2>\n    <p>月齢に合わせた固さ・食材で作られた離乳食や幼児食、成長期の子どもの食事、ベビー用品と食品をまとめて届けてくれるネットスーパーなど、子育て家庭の負担を減らす宅配サービスをまとめたカテゴリです。</p>')
rep('<p>裏ごしや刻みなど手間のかかる調理を代替できるため、初めての離乳食作りや、忙しい時期の負担軽減に活用されています。</p>',
    '<p>離乳食は、裏ごしや刻みなど手間のかかる調理を代替できるため、初めての離乳食作りや、忙しい時期の負担軽減に活用されています。ベビー用品や食材の買い物は、重い荷物を運ぶ手間や外出の負担を減らせます。</p>')
rep('      <li>仕事復帰などで離乳食作りの時間が取りにくい方</li>\n',
    '      <li>仕事復帰などで離乳食作りの時間が取りにくい方</li>\n      <li>おむつ・ミルクなどのベビー用品と食材を、まとめて自宅に届けてほしい方</li>\n')
rep('      <div class="merit-box"><h3>手作りと併用したい</h3>',
    '      <div class="merit-box"><h3>ベビー用品も食材もまとめて買いたい</h3><p>おむつ・ミルクと食品・日用品を一度に注文。例：<a href="mamaraku-bin/">ママラク便＋</a>。</p></div>\n      <div class="merit-box"><h3>手作りと併用したい</h3>')
rep('<h2>離乳食宅配比較表</h2>', '<h2>子育て・キッズ向け宅配 比較表</h2>')
row = ('          <tr class="clickable-row" onclick="location.href=\'mamaraku-bin/\'">\n'
       '            <td>ママラク便＋</td>\n'
       '            <td>アカチャンホンポのベビー用品とイトーヨーカドーの食品・日用品を、月額498円（税込）の会員でまとめて注文できるネットスーパー</td>\n'
       '            <td>おむつ・ミルクと食材の買い物を、自宅で済ませたい子育て家庭</td>\n'
       '            <td><a href="mamaraku-bin/">記事を読む</a></td>\n'
       '          </tr>\n')
i = t.index('</tbody>'); i = t.rfind('\n', 0, i) + 1
t = t[:i] + row + t[i:]
rep('    {"@type": "ListItem", "position": 3, "url": "https://takuhaishoku-navi.net/baby-food/mogumodeli/"}\n',
    '    {"@type": "ListItem", "position": 3, "url": "https://takuhaishoku-navi.net/baby-food/mogumodeli/"},\n    {"@type": "ListItem", "position": 4, "url": "https://takuhaishoku-navi.net/baby-food/mamaraku-bin/"}\n')
# FAQ: 1問追加(HTML + JSON-LD)
q = 'ベビー用品と食品をまとめて注文できるサービスはありますか？'
a = 'ネットスーパーの月額サービスに、ベビー用品と食品・日用品をまとめて注文できるものがあります。たとえば「ママラク便＋」は、アカチャンホンポとイトーヨーカドーの商品を扱うと案内されています。配送エリアや取扱商品は地域で異なるため、登録前に確認しましょう。'
faq_html = ('    <div class="intro-block">\n      <h3>Q. ' + q + '</h3>\n      <p>A. ' + a + '</p>\n    </div>\n')
i = t.index('  </section>', t.index('<h3>Q. はちみつは使われていますか？</h3>'))
t = t[:i] + faq_html + t[i:]
import json
jq = ',\n    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": %s\n      }\n    }' % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))
j = t.index('\n  ]\n}\n</script>', t.index('"@type": "FAQPage"'))
t = t[:j] + jq + t[j:]
wr(f, t)

# 3) sitemap / トップ
t = rd('sitemap.xml')
mark = '  <url><loc>' + B + 'baby-food/mogumodeli/</loc><lastmod>2026-12-08</lastmod></url>\n'
assert mark in t
wr('sitemap.xml', t.replace(mark, mark + '  <url><loc>' + B + 'baby-food/mamaraku-bin/</loc><lastmod>2026-12-24</lastmod></url>\n'))

t = rd('index.html')
old = '<p>手作りが大変な離乳食期に役立つ、宅配の離乳食サービスを紹介します。</p>'
assert old in t
t = t.replace(old, '<p>離乳食・幼児食や、ベビー用品と食品のまとめ買いなど、子育て家庭に役立つ宅配サービスを紹介します。</p>')
li = ('      <li><span class="cat">' + NEW + '</span><a href="baby-food/mamaraku-bin/">ママラク便＋の評判・口コミ</a>'
      '<p>ベビー用品と食品・日用品をまとめて届けるネットスーパーの月額サービスの料金・送料・初回クーポンをまとめました。</p></li>\n')
a_ = t.index('<ul class="new-list">') + len('<ul class="new-list">\n')
wr('index.html', t[:a_] + li + t[a_:])
print('done')
