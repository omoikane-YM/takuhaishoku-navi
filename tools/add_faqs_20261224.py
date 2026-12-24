"""2026-12-24 Search Console の検索語に合わせて、FAQ(HTML + FAQPage JSON-LD)を追加する。冪等。
事実は 2026-12-24 に公式サイトで確認した内容のみ。"""
import os, re, json, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')

ADD = {
 'frozen-meal/delipicks': [
  ('支払い方法は何がありますか？',
   '公式サイト（特定商取引法に基づく表記）では、クレジットカード（VISA・MasterCard・JCB・AMEX・Diners）、Amazon Pay、コンビニ後払い（ミライ払い）が案内されています。代金は前払いで、コンビニ後払いには手数料297円（税込）がかかります。'),
  ('返品や、解約・休会はできますか？',
   '公式サイトでは、サービスの性質上、配達完了後の返品は受け付けていないと案内されています。一方で、注文確定日の前なら、マイページからスキップ・キャンセル・プラン変更ができ、休会も指定の期間内であれば手続きできるとされています。注文確定後は料理の手作りが始まるため、変更が難しくなります。中途解約の条件は利用規約に定められているので、申し込む前に確認しておきましょう。'),
 ],
 'otoriyose/nikuno-sakano': [
  ('送料はいくらですか？',
   '公式サイトによると、送料は送付先によって異なり、税込で、東北・関東・甲信越などは1,105円、静岡・愛知・北陸などは1,215円、近畿は1,325円、中国・四国は1,545円、九州・沖縄は1,765円、北海道は1,435円です（送料込みの商品を除く）。1配送先につき10,000円（税込）以上の購入なら、送料は無料です。クール便の追加料金は0円と案内されています。'),
  ('焼肉店の「米沢牛 焼肉 さかの」とは関係がありますか？',
   '公式の通販サイトには、「焼肉店のご案内」と「精肉店のご案内」のページがあり、通販のほかに、米沢市の焼肉店と精肉店も紹介されています。店での食事や店頭での買い物は、通販とは別の窓口になるため、営業時間や定休日は公式サイトの店舗案内で確認してください。なお、通販の商品発送とお問い合わせは火曜定休で、都合により変わる場合があります。'),
 ],
}

def esc(s): return html.escape(s, quote=False)

for slug, items in ADD.items():
    p = os.path.join(ROOT, slug, 'index.html')
    s = open(p, encoding='utf8').read()
    new = [(q, a) for q, a in items if ('Q. ' + esc(q)) not in s]
    if not new:
        print('skip', slug); continue
    # HTML: 最後の faq-item の後ろに追加
    last = s.rindex('      </div>\n', 0, s.index('</section>', s.index('class="faq-list"')))
    # 既存の最後のfaq-itemの終端直後
    end = last + len('      </div>\n')
    block = ''.join(f'      <div class="faq-item">\n        <h3>Q. {esc(q)}</h3>\n        <p>A. {esc(a)}</p>\n      </div>\n' for q, a in new)
    s = s[:end] + block + s[end:]
    # JSON-LD: FAQPage の mainEntity 末尾
    i = s.index('"@type": "FAQPage"')
    j = s.index('\n  ]\n}', i)
    jq = ''.join(',\n    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": %s\n      }\n    }' % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False)) for q, a in new)
    s = s[:j] + jq + s[j:]
    open(p, 'w', encoding='utf8', newline='').write(s)
    print('added', len(new), slug)
