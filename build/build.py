#!/usr/bin/env python3
"""Static site generator for the Ryota Fujimaki renewal proposal.
Run:  python3 build/build.py   (writes HTML into the repo root)
All content lives in build/content.py. Asset URLs get a content hash for cache busting."""
import hashlib, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *  # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = '/fujimaki'          # GitHub Pages project path. Set to '' for a custom domain.
SITE = 'https://silverfoxproductionatl-rgb.github.io' + BASE
E = html.escape

def h(path):
    with open(os.path.join(ROOT, path), 'rb') as f:
        return hashlib.sha1(f.read()).hexdigest()[:10]

V_CSS, V_JS = h('assets/css/style.css'), h('assets/js/site.js')

def u(lang, page):
    p = '' if page == 'home' else page + '/'
    return f"{BASE}/{'en/' if lang == 'en' else ''}{p}"

T = {
 'ja': dict(name='藤巻亮太', open='詳しく見る', more='一覧を見る', end='終了',
            menu=[('news','NEWS','ニュース'),('live','LIVE','ライブ'),('profile','PROFILE','プロフィール'),('discography','DISCOGRAPHY','ディスコグラフィ')],
            ext=[('MOVIE','動画（YouTube）',LINKS['youtube']),('GOODS','グッズ',LINKS['goods']),('FANCLUB','ファンクラブ',LINKS['fc'])],
            proposal='このサイトはリニューアルのデザイン提案用サンプルです。最新の公式情報は現行の公式サイトをご確認ください。',
            skip='本文へスキップ'),
 'en': dict(name='Ryota Fujimaki', open='View details', more='View all', end='Ended',
            menu=[('news','NEWS','News'),('live','LIVE','Live'),('profile','PROFILE','Profile'),('discography','DISCOGRAPHY','Discography')],
            ext=[('MOVIE','YouTube',LINKS['youtube']),('GOODS','Official store',LINKS['goods']),('FANCLUB','Fan club',LINKS['fc'])],
            proposal='This site is a renewal design proposal. For the latest official information, please see the current official website.',
            skip='Skip to content'),
}

def head(lang, page, title, desc):
    other = 'en' if lang == 'ja' else 'ja'
    canon = SITE + u(lang, page)[len(BASE):]
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="ja" href="{SITE + u('ja', page)[len(BASE):]}">
<link rel="alternate" hreflang="en" href="{SITE + u('en', page)[len(BASE):]}">
<link rel="alternate" hreflang="x-default" href="{SITE + u('ja', page)[len(BASE):]}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/ogp.png">
<meta property="og:locale" content="{'ja_JP' if lang=='ja' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<meta name="photo-repo" content="silverfoxproductionatl-rgb/fujimaki">
<link rel="icon" href="{BASE}/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{BASE}/assets/css/style.css?v={V_CSS}">
<script type="application/ld+json">{JSONLD}</script>
</head>
<body>
<a class="sr-only" href="#main">{T[lang]['skip']}</a>
'''

def navbar(lang, page):
    t = T[lang]
    other = 'en' if lang == 'ja' else 'ja'
    cur = ' aria-current="page"'
    items = ''.join(f'<li><a href="{u(lang,k)}"{cur if k==page else ""}>{en}</a></li>' for k,en,_ in t['menu'])
    items += ''.join(f'<li><a href="{url}" target="_blank" rel="noopener">{en}</a></li>' for en,_,url in t['ext'])
    drawer = ''.join(f'<li><a href="{u(lang,k)}">{en}<small>{ja}</small></a></li>' for k,en,ja in t['menu'])
    drawer += ''.join(f'<li><a href="{url}" target="_blank" rel="noopener">{en}<small>{ja}</small></a></li>' for en,ja,url in t['ext'])
    drawer += f'<li><a href="{u(lang,"home")}#contact">CONTACT<small>{"お問い合わせ" if lang=="ja" else "Contact"}</small></a></li>'
    if lang == 'ja':
        sw = f'<span aria-current="true">JP</span><a href="{u("en",page)}" hreflang="en" lang="en">EN</a>'
    else:
        sw = f'<a href="{u("ja",page)}" hreflang="ja" lang="ja">JP</a><span aria-current="true">EN</span>'
    return f'''<header class="nav">
<div class="nav-in">
<a class="logo" href="{u(lang,'home')}" aria-label="{t['name']} {'トップページ' if lang=='ja' else 'home'}"><img src="{BASE}/assets/img/logo_hori.svg" alt="藤巻亮太 Ryota Fujimaki" width="226" height="22"></a>
<nav aria-label="Main"><ul class="menu">{items}</ul></nav>
<div class="lang" aria-label="Language">{sw}</div>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="drawer"><i></i><i></i><i></i></button>
</div>
</header>
<div class="drawer" id="drawer"><ul>{drawer}</ul></div>
'''

def footer(lang, page):
    t = T[lang]
    credit_url = 'https://silverfoxpro.com/jap/' if lang == 'ja' else 'https://silverfoxpro.com/'
    links = ''.join(f'<a href="{u(lang,k)}">{en}</a>' for k,en,_ in t['menu'])
    links += ''.join(f'<a href="{url}" target="_blank" rel="noopener">{en}</a>' for en,_,url in t['ext'])
    links += f'<a href="{LINKS["column"]}" target="_blank" rel="noopener">COLUMN</a>'
    return f'''<footer class="foot">
<div class="wrap foot-in">
<nav aria-label="Footer">{links}</nav>
<p class="proposal">{t['proposal']}</p>
<small>Copyright 2020 FUJIMAKI RYOTA All Rights Reserved.</small>
<p class="credit">Website designed by <a href="{credit_url}" target="_blank" rel="noopener"><b>Silver Fox Production ATL, Inc.</b></a></p>
</div>
</footer>
<script src="{BASE}/assets/js/site.js?v={V_JS}" defer></script>
</body>
</html>
'''

def card(vis, body_html, detail_html, label):
    return (f'<article class="card rv" tabindex="0" role="button" aria-haspopup="dialog" aria-label="{E(label)}">'
            f'<div class="cv">{vis}</div><div class="cb">{body_html}</div>'
            f'<div class="card-detail">{detail_html}</div></article>')

def tile(top, big, c, cls='', date=False, photo=''):
    c1, c2, c3 = c
    dp = f' data-photo="{photo}"' if photo else ''
    inner = f'<span class="date">{big}</span>' if date else f'<span class="big">{big}</span>'
    return f'<div class="tile {cls}"{dp} style="--c1:{c1};--c2:{c2};--c3:{c3}"><span class="tl">{top}</span>{inner}</div>'

PAL = [('#3E5C7A','#121826','rgba(241,176,122,.55)'), ('#C95726','#5A2414','rgba(255,214,150,.5)'),
       ('#6F7F5E','#1F2A1C','rgba(241,210,140,.45)'), ('#2B3446','#0C1018','rgba(130,170,210,.5)'),
       ('#8C6A4A','#2A1D12','rgba(255,200,150,.45)'), ('#5B6E8F','#1A2236','rgba(250,190,140,.5)')]

# ---------------- NEWS ----------------
def news_cards(lang, items):
    out = []
    for i, n in enumerate(items):
        y, m, d = n['date']
        cat = n['cat'][lang]
        title = n['title'][lang]
        vis = tile(f'{y} · {cat.upper() if lang=="en" else cat}', f'{m:02d}.{d:02d}', PAL[i % len(PAL)], 'ridge', date=True)
        body = f'<div class="meta"><time datetime="{y}-{m:02d}-{d:02d}">{y}.{m:02d}.{d:02d}</time><span class="tag">{E(cat)}</span></div><p class="t">{E(title)}</p><span class="open">{T[lang]["open"]}</span>'
        summ = n.get('body', {}).get(lang, '')
        src = ('現行サイトの記事を見る' if lang == 'ja' else 'Original article (Japanese)')
        det = (f'<div class="pmeta"><time>{y}.{m:02d}.{d:02d}</time><span class="tag">{E(cat)}</span></div><h2>{E(title)}</h2>{summ}'
               f'<div class="btns"><a class="btn" href="{OLD}{n["url"]}" target="_blank" rel="noopener">{src} <span class="arr">→</span></a></div>')
        out.append(card(vis, body, det, title))
    return ''.join(out)

# ---------------- LIVE ----------------
def tour_cards(lang):
    out = []
    for i, s in enumerate(TOUR['dates']):
        m, d, dow = s['m'], s['d'], s['dow'][lang]
        pref, venue = s['pref'][lang], s['venue'][lang]
        vis = tile('ACOUSTIC TOUR 2026', f'{m}.{d}<small>{dow}</small>', PAL[(i+1) % len(PAL)], 'ridge', date=True, photo='tour2026')
        body = f'<div class="meta"><span>{E(pref)}</span><span class="tag end">{T[lang]["end"]}</span></div><p class="t">{E(venue)}</p><span class="open">{T[lang]["open"]}</span>'
        pg = ''.join(f'<a class="btn" href="{url}" target="_blank" rel="noopener">{name} <span class="arr">→</span></a>' for name, url in GUIDES[lang])
        if lang == 'ja':
            det = (f'<div class="pmeta"><span>藤巻亮太 Acoustic Tour 2026</span><span class="tag end">公演終了</span></div>'
                   f'<h2>2026年{m}月{d}日（{dow}）{E(pref)}</h2>'
                   f'<dl class="dl"><dt>会場</dt><dd>{E(venue)}</dd><dt>出演</dt><dd>藤巻亮太 ほか</dd><dt>料金</dt><dd>全席指定 7,000円（税込）</dd>'
                   f'<dt>開場・開演</dt><dd>現行サイトに記載なし</dd></dl>'
                   f'<p class="note">本公演は終了しました。チケット販売ページ（参考）</p><div class="btns">{pg}</div>')
        else:
            det = (f'<div class="pmeta"><span>Acoustic Tour 2026</span><span class="tag end">Ended</span></div>'
                   f'<h2>{MONTHS[m]} {d}, 2026 ({dow}), {E(pref)}</h2>'
                   f'<dl class="dl"><dt>Venue</dt><dd>{E(venue)}</dd><dt>Artist</dt><dd>Ryota Fujimaki and guests</dd><dt>Tickets</dt><dd>All seats reserved, ¥7,000 (tax included)</dd>'
                   f'<dt>Times</dt><dd>Not listed on the current site</dd></dl>'
                   f'<p class="note">This show has ended. Ticket pages for reference:</p><div class="btns">{pg}</div>')
        out.append(card(vis, body, det, f'{m}/{d} {pref} {venue}'))
    return ''.join(out)

def mt_card(lang):
    M = MTF
    vis = tile('MT.FUJIMAKI 2026', 'Mt.FUJIMAKI<br>2026', PAL[2], 'ridge', photo='mtfujimaki2026')
    if lang == 'ja':
        body = '<div class="meta"><time datetime="2026-10-03">2026.10.03 SAT</time><span class="tag end">終了</span></div><p class="t">Mt.FUJIMAKI 2026</p><p class="s">山中湖交流プラザ きらら（山梨県山中湖村）</p><span class="open">詳しく見る</span>'
        guests = ''.join(f'<li>{E(g)}</li>' for g in M['guests']['ja'])
        tix = ''.join(f'<li>{E(a)}　{b}</li>' for a, b in M['tickets']['ja'])
        det = ('<div class="pmeta"><span>野外音楽フェス</span><span class="tag end">開催終了</span></div><h2>Mt.FUJIMAKI 2026</h2>'
               '<p>藤巻亮太が地元・山梨で2018年に立ち上げた野外音楽フェスティバル。</p>'
               '<dl class="dl"><dt>日程</dt><dd>2026年10月3日（土）開場 11:00／開演 12:00</dd>'
               '<dt>会場</dt><dd>山中湖交流プラザ きらら<br>〒401-0502 山梨県南都留郡山中湖村平野479-2</dd></dl>'
               f'<h3 class="sub" style="font-size:17px;margin:16px 0 4px">発表済みゲスト</h3><ul class="lines">{guests}</ul>'
               f'<h3 class="sub" style="font-size:17px;margin:16px 0 4px">チケット（税込）</h3><ul class="lines">{tix}</ul>'
               '<p class="note">高校生以下は入場無料（詳細は公式サイトにて告知）。雨天決行・荒天中止。</p>'
               f'<div class="btns"><a class="btn solid" href="{LINKS["mtf"]}" target="_blank" rel="noopener">Mt.FUJIMAKI 公式サイト <span class="arr">→</span></a></div>')
    else:
        body = '<div class="meta"><time datetime="2026-10-03">2026.10.03 SAT</time><span class="tag end">Ended</span></div><p class="t">Mt.FUJIMAKI 2026</p><p class="s">Yamanakako Koryu Plaza Kirara, Yamanashi</p><span class="open">View details</span>'
        guests = ''.join(f'<li>{E(g)}</li>' for g in M['guests']['en'])
        tix = ''.join(f'<li>{E(a)}: {b}</li>' for a, b in M['tickets']['en'])
        det = ('<div class="pmeta"><span>Outdoor music festival</span><span class="tag end">Ended</span></div><h2>Mt.FUJIMAKI 2026</h2>'
               '<p>The outdoor music festival Ryota Fujimaki started in his home prefecture of Yamanashi in 2018.</p>'
               '<dl class="dl"><dt>Date</dt><dd>Saturday, October 3, 2026. Doors 11:00, show 12:00</dd>'
               '<dt>Venue</dt><dd>Yamanakako Koryu Plaza Kirara<br>479-2 Hirano, Yamanakako, Minamitsuru, Yamanashi 401-0502</dd></dl>'
               f'<h3 class="sub" style="font-size:17px;margin:16px 0 4px">Announced guests</h3><ul class="lines">{guests}</ul>'
               f'<h3 class="sub" style="font-size:17px;margin:16px 0 4px">Tickets (tax included)</h3><ul class="lines">{tix}</ul>'
               '<p class="note">Free admission for high school students and younger (details announced on the official site). The festival goes ahead in rain and is canceled only in severe weather.</p>'
               f'<div class="btns"><a class="btn solid" href="{LINKS["mtf"]}" target="_blank" rel="noopener">Mt.FUJIMAKI official site <span class="arr">→</span></a></div>')
    return card(vis, body, det, 'Mt.FUJIMAKI 2026')

def tour_feature(lang):
    vis = tile('ACOUSTIC TOUR 2026', 'Acoustic<br>Tour 2026', PAL[0], 'ridge', photo='tour2026')
    rows = ''.join(f'<li>{s["m"]}/{s["d"]}（{s["dow"]["ja"]}）{E(s["pref"]["ja"])}　{E(s["venue"]["ja"])}</li>' if lang=='ja'
                   else f'<li>{MONTHS[s["m"]][:3]} {s["d"]} ({s["dow"]["en"]}), {E(s["pref"]["en"])}: {E(s["venue"]["en"])}</li>' for s in TOUR['dates'])
    if lang == 'ja':
        body = '<div class="meta"><span>2026.10.25 – 11.29</span><span class="tag end">終了</span></div><p class="t">藤巻亮太 Acoustic Tour 2026</p><p class="s">山梨・福岡・福井・大阪・東京 全6公演</p><span class="open">詳しく見る</span>'
        det = (f'<div class="pmeta"><span>全6公演</span><span class="tag end">全公演終了</span></div><h2>藤巻亮太 Acoustic Tour 2026</h2><ul class="lines">{rows}</ul>'
               f'<dl class="dl"><dt>料金</dt><dd>全席指定 7,000円（税込）</dd></dl><div class="btns"><a class="btn" href="{u(lang,"live")}">公演一覧 <span class="arr">→</span></a></div>')
    else:
        body = '<div class="meta"><span>2026.10.25 to 11.29</span><span class="tag end">Ended</span></div><p class="t">Acoustic Tour 2026</p><p class="s">Six shows in Yamanashi, Fukuoka, Fukui, Osaka and Tokyo</p><span class="open">View details</span>'
        det = (f'<div class="pmeta"><span>6 shows</span><span class="tag end">Ended</span></div><h2>Ryota Fujimaki Acoustic Tour 2026</h2><ul class="lines">{rows}</ul>'
               f'<dl class="dl"><dt>Tickets</dt><dd>All seats reserved, ¥7,000 (tax included)</dd></dl><div class="btns"><a class="btn" href="{u(lang,"live")}">All dates <span class="arr">→</span></a></div>')
    return card(vis, body, det, 'Acoustic Tour 2026')

# ---------------- DISCOGRAPHY ----------------
def disc_cards(lang, items, offset=0):
    out = []
    for i, r in enumerate(items):
        y, m, d = r['date']
        ds = f'{y}.{m:02d}' + (f'.{d:02d}' if d else '')
        typ = r['type'][lang]
        big = E(r['title']).replace(' / ', '<br>')
        key = 'disc-' + f'{y}{m:02d}' + (f'{d:02d}' if d else '') + ('-remio' if r['artist']['en']=='Remioromen' else '')
        vis = tile(f'{typ.upper() if lang=="en" else typ}', big, PAL[(i + offset) % len(PAL)], photo=key)
        body = f'<div class="meta"><time>{ds}</time></div><p class="t">{E(r["title"])}</p><p class="s">{E(typ)}</p>'
        extra = r.get('note', {}).get(lang, '')
        if lang == 'ja':
            det = (f'<div class="pmeta"><span>{E(r["artist"]["ja"])}</span></div><h2>{E(r["title"])}</h2>'
                   f'<dl class="dl"><dt>形態</dt><dd>{E(typ)}</dd><dt>発売日</dt><dd>{y}年{m}月' + (f'{d}日' if d else '') + f'</dd></dl>{extra}'
                   '<p class="note">収録曲は公式情報の提供後に掲載します。</p>')
        else:
            det = (f'<div class="pmeta"><span>{E(r["artist"]["en"])}</span></div><h2>{E(r["title"])}</h2>'
                   f'<dl class="dl"><dt>Format</dt><dd>{E(typ)}</dd><dt>Released</dt><dd>{MONTHS[m]}' + (f' {d},' if d else '') + f' {y}</dd></dl>{extra}'
                   '<p class="note">Track lists will be added once official information is provided.</p>')
        out.append(card(vis, body, det, r['title']))
    return ''.join(out)

# ---------------- HISTORY ----------------
def hist_cards(lang):
    out = []
    for i, hh in enumerate(HISTORY):
        vis = tile('HISTORY', f'{hh["y"]}', PAL[i % len(PAL)], 'ridge', date=True)
        body = f'<p class="t">{E(hh["t"][lang])}</p><span class="open">{T[lang]["open"]}</span>'
        det = f'<div class="pmeta"><span>{hh["y"]}</span></div><h2>{E(hh["t"][lang])}</h2>{hh["b"][lang]}'
        out.append(card(vis, body, det, f'{hh["y"]} {hh["t"][lang]}'))
    return ''.join(out)

def photo_ph(lang, what):
    return (f'<div class="ph" data-photo="profile"><span><b>PHOTO</b>{"公式写真の配置枠" if lang=="ja" else "Official photo slot"}<br>{what}</span></div>')

def links_tiles(lang):
    items = LINK_TILES[lang]
    return ''.join(f'<a class="ltile rv" href="{url}" target="_blank" rel="noopener"><b>{t}</b><span>{d}</span><i>↗</i></a>' for t, d, url in items)

def contact(lang):
    sns = ''.join(f'<a href="{url}" target="_blank" rel="noopener">{n}</a>' for n, url in SNS)
    if lang == 'ja':
        return f'''<section class="sec" id="contact"><div class="wrap"><div class="contact rv">
<div><h2>CONTACT</h2><p>出演のご依頼・お問い合わせはメールにてお願いいたします。<br>所属事務所：株式会社サニーアーツ</p><div class="sns">{sns}</div></div>
<div><a class="btn" href="mailto:info@fujimakiryota.com">info@fujimakiryota.com <span class="arr">→</span></a></div>
</div></div></section>'''
    return f'''<section class="sec" id="contact"><div class="wrap"><div class="contact rv">
<div><h2>CONTACT</h2><p>For booking requests and other inquiries, please contact us by email.<br>Management: Sunny Arts Inc.</p><div class="sns">{sns}</div></div>
<div><a class="btn" href="mailto:info@fujimakiryota.com">info@fujimakiryota.com <span class="arr">→</span></a></div>
</div></div></section>'''

def grid(cls, group, inner, mw=560, mh=680, par='16/9'):
    return f'<div class="grid {cls}" data-group="{group}" data-mw="{mw}" data-mh="{mh}" data-par="{par}">{inner}</div>'

def sec_head(en, sub, link=None, lt=''):
    a = f'<a class="more" href="{link}">{lt} →</a>' if link else ''
    return f'<div class="sec-head"><h2>{en}<small>{sub}</small></h2>{a}</div>'

def phead(lang, k, title):
    home = 'トップ' if lang == 'ja' else 'Home'
    return f'<div class="phead"><div class="wrap"><p class="crumb"><a href="{u(lang,"home")}">{home}</a> / {E(title)}</p><p class="k">{k}</p><h1>{E(title)}</h1></div></div>'

# ---------------- PAGES ----------------
def page_home(lang):
    t = T[lang]
    news_top = news_cards(lang, NEWS[:6])
    disc_top = disc_cards(lang, SOLO[:4])
    if lang == 'ja':
        hero = f'''<section class="hero" aria-label="藤巻亮太">
<div class="hero-copy"><p class="hero-kicker">OFFICIAL WEBSITE</p><h1><img class="hero-logo" src="{BASE}/assets/img/logo_hori.svg" alt="藤巻亮太 Ryota Fujimaki" width="226" height="22"></h1>
<p class="lead">山梨県笛吹市出身。2000年にレミオロメンを結成し、2012年よりソロとして活動。地元・山梨で野外音楽フェス「Mt.FUJIMAKI」を主催。</p>
<div class="hero-cta"><a class="btn solid" href="#live">ライブ情報 <span class="arr">→</span></a><a class="btn" href="#news">最新ニュース</a></div></div>
<div class="wrap"><div class="hero-media" data-photo="hero">{HERO_SVG}</div></div></section>'''
        prof = f'''<section class="sec" id="profile"><div class="wrap">{sec_head('PROFILE','プロフィール',u(lang,'profile'),'プロフィールを見る')}
<div class="prof rv"><div class="pv">{photo_ph(lang,'アーティスト写真')}</div><div><h2 class="name">藤巻亮太</h2><p class="roman">RYOTA FUJIMAKI</p>
<div class="prose"><p>1980年生まれ、山梨県笛吹市出身。2000年12月、同級生3人でレミオロメンを結成し、2003年にメジャーデビュー。「3月9日」「粉雪」などのヒット曲を生み出す。</p>
<p>2012年2月にレミオロメンの活動休止を発表し、ソロ活動を開始。2018年からは地元・山梨で野外音楽フェス「Mt.FUJIMAKI」を主催している。</p></div>
<div class="btns"><a class="btn" href="{u(lang,'profile')}">プロフィール・年譜 <span class="arr">→</span></a><a class="btn" href="{u(lang,'discography')}">ディスコグラフィ <span class="arr">→</span></a></div></div></div></div></section>'''
        heads = [('NEWS','ニュース','ニュース一覧'),('LIVE','ライブ・イベント','ライブ一覧'),('DISCOGRAPHY','最新リリース','作品一覧'),('LINKS','オフィシャルリンク','')]
    else:
        hero = f'''<section class="hero" aria-label="Ryota Fujimaki">
<div class="hero-copy"><p class="hero-kicker">OFFICIAL WEBSITE</p><h1><img class="hero-logo" src="{BASE}/assets/img/logo_hori.svg" alt="藤巻亮太 Ryota Fujimaki" width="226" height="22"></h1>
<p class="lead">Singer and songwriter from Fuefuki, Yamanashi. He formed Remioromen in 2000, has performed solo since 2012, and hosts the outdoor music festival Mt.FUJIMAKI in his home prefecture.</p>
<div class="hero-cta"><a class="btn solid" href="#live">Live <span class="arr">→</span></a><a class="btn" href="#news">Latest news</a></div></div>
<div class="wrap"><div class="hero-media" data-photo="hero">{HERO_SVG}</div></div></section>'''
        prof = f'''<section class="sec" id="profile"><div class="wrap">{sec_head('PROFILE','About Ryota Fujimaki',u(lang,'profile'),'Full profile')}
<div class="prof rv"><div class="pv">{photo_ph(lang,'Artist photo')}</div><div><h2 class="name">Ryota Fujimaki</h2><p class="roman">藤巻亮太</p>
<div class="prose"><p>Born in 1980 in Fuefuki, Yamanashi. In December 2000 he formed the band Remioromen with three classmates, and the band made its major debut in 2003. Their songs “3月9日” and “粉雪” became hits.</p>
<p>In February 2012 he announced that Remioromen would go on hiatus and began his solo career. Since 2018 he has hosted Mt.FUJIMAKI, an outdoor music festival in his home prefecture of Yamanashi.</p></div>
<div class="btns"><a class="btn" href="{u(lang,'profile')}">Profile and history <span class="arr">→</span></a><a class="btn" href="{u(lang,'discography')}">Discography <span class="arr">→</span></a></div></div></div></div></section>'''
        heads = [('NEWS','Latest updates','All news'),('LIVE','Live and events','All live dates'),('DISCOGRAPHY','Latest releases','All releases'),('LINKS','Official links','')]
    live_inner = tour_feature(lang) + mt_card(lang)
    body = f'''<main id="main">{hero}
<section class="sec" id="news"><div class="wrap">{sec_head(heads[0][0],heads[0][1],u(lang,'news'),heads[0][2])}{grid('g-news','news-top',news_top)}</div></section>
<section class="sec" id="live"><div class="wrap">{sec_head(heads[1][0],heads[1][1],u(lang,'live'),heads[1][2])}{grid('g-feat','live-top',live_inner,mw=600,mh=720)}</div></section>
{prof}
<section class="sec" id="discography"><div class="wrap">{sec_head(heads[2][0],heads[2][1],u(lang,'discography'),heads[2][2])}{grid("g-disc","disc-top",disc_top,mw=480,mh=720,par="1/1")}</div></section>
<section class="sec" id="links"><div class="wrap">{sec_head(heads[3][0],heads[3][1])}<div class="grid g-link">{links_tiles(lang)}</div></div></section>
{contact(lang)}</main>'''
    title = '藤巻亮太 オフィシャルサイト | RYOTA FUJIMAKI' if lang == 'ja' else 'Ryota Fujimaki Official Website'
    desc = ('シンガーソングライター藤巻亮太のオフィシャルサイト。最新ニュース、ライブ情報、プロフィール、ディスコグラフィ。' if lang == 'ja'
            else 'Official website of singer and songwriter Ryota Fujimaki: news, live dates, profile and discography.')
    return head(lang, 'home', title, desc) + navbar(lang, 'home') + body + footer(lang, 'home')

def page_news(lang):
    title = 'ニュース' if lang == 'ja' else 'News'
    inner = grid('g-news', 'news-all', news_cards(lang, NEWS))
    note = ('<p class="note" style="margin-top:20px">掲載は現行サイトのニュース一覧（2025年4月〜2026年7月）より。</p>' if lang=='ja'
            else '<p class="note" style="margin-top:20px">Items carried over from the current site (April 2025 to July 2026). Original articles are in Japanese.</p>')
    body = f'<main id="main">{phead(lang,"NEWS",title)}<section class="sec"><div class="wrap">{inner}{note}</div></section></main>'
    return head(lang,'news',f'{title} | {"藤巻亮太" if lang=="ja" else "Ryota Fujimaki"}', 'ニュース一覧' if lang=='ja' else 'News from Ryota Fujimaki') + navbar(lang,'news') + body + footer(lang,'news')

def page_live(lang):
    title = 'ライブ' if lang == 'ja' else 'Live'
    if lang == 'ja':
        intro = '<div class="prose"><p>藤巻亮太 Acoustic Tour 2026（全6公演）、Mt.FUJIMAKI 2026 はいずれも終了しました。新しい公演情報はニュースでお知らせします。</p></div>'
        h1, h2 = '藤巻亮太 Acoustic Tour 2026', 'Mt.FUJIMAKI 2026'
    else:
        intro = '<div class="prose"><p>Acoustic Tour 2026 (six shows) and Mt.FUJIMAKI 2026 have both ended. New dates will be announced in the news section.</p></div>'
        h1, h2 = 'Acoustic Tour 2026', 'Mt.FUJIMAKI 2026'
    body = (f'<main id="main">{phead(lang,"LIVE",title)}<section class="sec"><div class="wrap">{intro}'
            f'<h3 class="sub">{h1}</h3>{grid("g-live","tour2026",tour_cards(lang),mw=540,mh=640)}'
            f'<h3 class="sub">{h2}</h3>{grid("g-feat","mtf2026",mt_card(lang),mw=600,mh=720)}</div></section></main>')
    return head(lang,'live',f'{title} | {"藤巻亮太" if lang=="ja" else "Ryota Fujimaki"}', 'ライブ・イベント情報' if lang=='ja' else 'Live dates and events') + navbar(lang,'live') + body + footer(lang,'live')

def page_profile(lang):
    title = 'プロフィール' if lang == 'ja' else 'Profile'
    if lang == 'ja':
        bio = '''<div class="prof rv"><div class="pv">''' + photo_ph(lang,'アーティスト写真') + '''</div><div><h2 class="name">藤巻亮太</h2><p class="roman">RYOTA FUJIMAKI</p><div class="prose">
<p>1980年生まれ、山梨県笛吹市出身。2000年12月、同級生3人でレミオロメンを結成し、2003年にメジャーデビュー。「3月9日」「粉雪」などのヒット曲を生み出す。</p>
<p>2012年2月にレミオロメンの活動休止を発表し、ソロ活動を開始。同年10月に1stアルバム『オオカミ青年』をリリース。2018年には地元・山梨で野外音楽フェス「Mt.FUJIMAKI」を立ち上げた。</p>
<p>2025年10月、長年所属したサンライズプロモーションから独立し、株式会社サニーアーツとして活動している。</p></div></div></div>'''
        hs = '年譜'
    else:
        bio = '''<div class="prof rv"><div class="pv">''' + photo_ph(lang,'Artist photo') + '''</div><div><h2 class="name">Ryota Fujimaki</h2><p class="roman">藤巻亮太</p><div class="prose">
<p>Born in 1980 in Fuefuki, Yamanashi. In December 2000 he formed Remioromen with three classmates, and the band made its major debut in 2003. The band’s hits include “3月9日” and “粉雪”.</p>
<p>In February 2012 he announced Remioromen’s hiatus and started his solo career, releasing his first solo album, オオカミ青年, that October. In 2018 he launched Mt.FUJIMAKI, an outdoor music festival in his home prefecture.</p>
<p>In October 2025 he left Sunrise Promotion, his management company of many years, and now works independently through his own office, Sunny Arts Inc.</p></div></div></div>'''
        hs = 'History'
    body = (f'<main id="main">{phead(lang,"PROFILE",title)}<section class="sec"><div class="wrap">{bio}</div></section>'
            f'<section class="sec"><div class="wrap">{sec_head("HISTORY",hs)}{grid("g-hist","history",hist_cards(lang),mw=540,mh=600)}</div></section></main>')
    return head(lang,'profile',f'{title} | {"藤巻亮太" if lang=="ja" else "Ryota Fujimaki"}', '藤巻亮太のプロフィールと年譜' if lang=='ja' else 'Profile and history of Ryota Fujimaki') + navbar(lang,'profile') + body + footer(lang,'profile')

def page_disc(lang):
    title = 'ディスコグラフィ' if lang == 'ja' else 'Discography'
    if lang == 'ja':
        s1, s2 = 'ソロ作品', 'レミオロメン（主な作品）'
        note = '<p class="note" style="margin-top:20px">現行サイトのプロフィールに記載の作品を掲載しています。</p>'
    else:
        s1, s2 = 'Solo', 'Remioromen (selected)'
        note = '<p class="note" style="margin-top:20px">Releases listed on the current site’s profile page. Titles are shown as officially released, in Japanese.</p>'
    body = (f'<main id="main">{phead(lang,"DISCOGRAPHY",title)}<section class="sec"><div class="wrap">'
            f'<h3 class="sub">{s1}</h3>{grid("g-disc","disc-solo",disc_cards(lang,SOLO),mw=480,mh=720,par="1/1")}'
            f'<h3 class="sub">{s2}</h3>{grid("g-disc","disc-remio",disc_cards(lang,REMIO,3),mw=480,mh=720,par="1/1")}{note}</div></section></main>')
    return head(lang,'discography',f'{title} | {"藤巻亮太" if lang=="ja" else "Ryota Fujimaki"}', '藤巻亮太の作品一覧' if lang=='ja' else 'Releases by Ryota Fujimaki') + navbar(lang,'discography') + body + footer(lang,'discography')

def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(s)

for lang in ('ja', 'en'):
    pre = '' if lang == 'ja' else 'en/'
    write(pre + 'index.html', page_home(lang))
    write(pre + 'news/index.html', page_news(lang))
    write(pre + 'live/index.html', page_live(lang))
    write(pre + 'profile/index.html', page_profile(lang))
    write(pre + 'discography/index.html', page_disc(lang))

# sitemap (kept for the future official launch; robots blocks crawling while this is a proposal)
pages = ['home', 'news', 'live', 'profile', 'discography']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for lang in ('ja', 'en'):
    for p in pages:
        sm += f'  <url><loc>{SITE}{u(lang,p)[len(BASE):]}</loc></url>\n'
sm += '</urlset>\n'
write('sitemap.xml', sm)
keys = ['hero','profile','tour2026','mtfujimaki2026'] + ['disc-' + f"{r['date'][0]}{r['date'][1]:02d}" + (f"{r['date'][2]:02d}" if r['date'][2] else '') + ('-remio' if r['artist']['en']=='Remioromen' else '') + '  ' + r['title'] for r in SOLO+REMIO]
write('assets/img/photos/PHOTO_LIST.txt', 'このフォルダに次の名前で写真を置くと自動で表示されます（.jpg / .jpeg / .png / .webp）\n\n' + '\n'.join(keys) + '\n')
print('built', V_CSS, V_JS)
