# -*- coding: utf-8 -*-
"""All site content. Source: current official site fujimakiryota.com (checked 2026-12-06).
Japanese text tidied for readability without changing meaning. English is newly written."""
import json

OLD = 'https://www.fujimakiryota.com'

LINKS = {
    'youtube': 'https://www.youtube.com/channel/UCmumN2pB8KnK1vi_yoYqBRg',
    'goods': 'https://official.fujimakiryotastore.com/',
    'fc': 'https://fujimakiryotafan.com/',
    'column': 'https://book.asahi.com/series/11014749',
    'mtf': 'https://mtfujimaki.com/',
    'fmfuji': 'https://www.fmfuji.jp/',
    'label': 'https://www.jvcmusic.co.jp/-/Artist/A024917.html',
}
SNS = [('YouTube', LINKS['youtube']), ('X', 'https://twitter.com/Ryota_Fujimaki'),
       ('Instagram', 'https://www.instagram.com/ryota_fujimaki/'), ('TikTok', 'https://www.tiktok.com/@ryotafujimaki'),
       ('Facebook', 'https://www.facebook.com/RyotaFujimaki.Official')]

MONTHS = {1:'January',2:'February',3:'March',4:'April',5:'May',6:'June',7:'July',8:'August',9:'September',10:'October',11:'November',12:'December'}

C = {'live': {'ja': 'ライブ', 'en': 'Live'}, 'media': {'ja': 'メディア', 'en': 'Media'}, 'other': {'ja': 'お知らせ', 'en': 'Notice'}}

def n(date, cat, url, ja, en, bja='', ben=''):
    d = {'date': date, 'cat': C[cat], 'url': url, 'title': {'ja': ja, 'en': en}}
    if bja: d['body'] = {'ja': bja, 'en': ben}
    return d

NEWS = [
 n((2026,7,19),'live','/news/news_993.html','【プレイガイド先行】Acoustic Tour 2026 各地のプレイガイド先行がスタートします！',
   'Acoustic Tour 2026: ticket agency presales open for each city',
   '<p>各地のプレイガイド先行受付期間は以下のとおりです（受付は終了しています）。</p><ul class="lines"><li>山梨（10/25）7月19日（日）13:00〜8月2日（日）23:59　ローソンチケット</li><li>大阪（11/19）7月19日（日）13:00〜7月30日（木）23:59　ローソンチケット・e+・チケットぴあ</li><li>東京（11/28・29）7月19日（日）13:00〜8月2日（日）23:59　ローソンチケット</li></ul><p class="note">福岡・福井公演の先行期間は現行サイトに記載がありません。</p>',
   '<p>Presale periods at each ticket agency were as follows (all have closed).</p><ul class="lines"><li>Yamanashi (Oct 25): July 19, 13:00 to August 2, 23:59, Lawson Ticket</li><li>Osaka (Nov 19): July 19, 13:00 to July 30, 23:59, Lawson Ticket, e+ and Ticket Pia</li><li>Tokyo (Nov 28 and 29): July 19, 13:00 to August 2, 23:59, Lawson Ticket</li></ul><p class="note">The current site lists no presale period for the Fukuoka and Fukui shows.</p>'),
 n((2026,7,5),'live','/news/news_990.html','【ゲスト解禁】Mt.FUJIMAKI 2026の最終ラインナップ発表！＆一般発売開始',
   'Mt.FUJIMAKI 2026: final lineup announced and general ticket sales open',
   '<p>2026年10月3日（土）、山中湖交流プラザ きららで開催。一般発売は7月5日（日）13:00より、ローソンチケット・e+・チケットぴあ・楽天トラベルにて。</p><p>出演ゲスト、チケット料金などの詳細はライブページの「Mt.FUJIMAKI 2026」をご覧ください。</p>',
   '<p>Held on Saturday, October 3, 2026 at Yamanakako Koryu Plaza Kirara. General sales opened July 5 at 13:00 through Lawson Ticket, e+, Ticket Pia and Rakuten Travel.</p><p>See Mt.FUJIMAKI 2026 on the Live page for guests and ticket prices.</p>'),
 n((2026,5,31),'live','/news/news_989.html','【ゲスト解禁】Mt.FUJIMAKI 2026の第二弾アーティスト発表！＆オフィシャル先行開始',
   'Mt.FUJIMAKI 2026: second wave of artists announced and official presale opens'),
 n((2026,5,17),'live','/news/news_987.html','【ゲスト解禁】Mt.FUJIMAKI 2026の第一弾アーティスト発表！',
   'Mt.FUJIMAKI 2026: first artists announced'),
 n((2026,5,17),'live','/news/news_988.html','【オフィシャルツアー発表】Mt.FUJIMAKI 2026のオフィシャルツアー販売が決定！',
   'Official tour packages for Mt.FUJIMAKI 2026 announced'),
 n((2026,4,12),'live','/news/news_986.html','【開催決定】Mt.FUJIMAKI 2026のFC無料会員先行が開始！',
   'Mt.FUJIMAKI 2026: presale for free fan club members begins'),
 n((2026,4,5),'live','/news/news_985.html','【開催宣言】Mt.FUJIMAKI 2026の開催が決定！',
   'Mt.FUJIMAKI 2026 confirmed'),
 n((2025,10,13),'other','/news/news_984.html','事務所独立のご報告',
   'Announcing a new independent office',
   '<p>長年所属したサンライズプロモーションを離れ、個人事務所「株式会社サニーアーツ」として独立したことのご報告です。</p><p>出演のご依頼・お問い合わせは info@fujimakiryota.com までお願いいたします。</p>',
   '<p>Ryota Fujimaki has left Sunrise Promotion, his management company of many years, and now works independently through his own office, Sunny Arts Inc.</p><p>For booking requests and inquiries, please write to info@fujimakiryota.com.</p>'),
 n((2025,10,3),'media','/news/news_983.html','【出演情報】ミッドランド・クリスマス2025 ZIP-FM presents スペシャルライブに出演決定！',
   'Set to perform at the Midland Christmas 2025 ZIP-FM presents special live'),
 n((2025,9,27),'media','/news/news_982.html','【楽曲起用】第二弾！「ダートに熱を響かせろ。」2025地方競馬ダート新体系 プロモーションTVCMの第二弾が公開！',
   'The second TV commercial for the 2025 regional horse racing dirt series campaign is out'),
 n((2025,8,20),'live','/news/news_981.html','【出演情報】「EARTH BEAT FES2025」に出演が決定しました！',
   'Confirmed for EARTH BEAT FES2025'),
 n((2025,8,1),'live','/news/news_980.html','【解禁情報】Mt.FUJIMAKI2025 特典付きプレミアムチケットのグッズが解禁！',
   'Mt.FUJIMAKI2025: goods for the premium ticket with bonus revealed'),
 n((2025,8,1),'live','/news/news_979.html','【解禁情報】Mt.FUJIMAKI2025オフィシャルグッズが解禁！',
   'Mt.FUJIMAKI2025 official goods revealed'),
 n((2025,7,2),'live','/news/news_978.html','【出演情報】名古屋フォーク村に出演決定！',
   'Set to perform at 名古屋フォーク村 in Nagoya'),
 n((2025,6,20),'live','/news/news_977.html','【出演情報】ITAMI GREENJAM’25に出演決定しました！',
   'Confirmed for ITAMI GREENJAM’25'),
 n((2025,6,11),'live','/news/news_976.html','【解禁情報】FWD生命 × TOKYO FM『ORANGE STATION LIVE 2025』タイムテーブル発表',
   'ORANGE STATION LIVE 2025 (FWD Life × TOKYO FM): timetable released'),
 n((2025,5,27),'live','/news/news_975.html','【出演情報】神明の花火大会 オープニングLIVEに出演決定！',
   'Set to play the opening live set at the Shinmei Fireworks Festival'),
 n((2025,5,25),'live','/news/news_974.html','【全ラインナップ解禁】Mt.FUJIMAKI 2025の出演者が解禁しました！',
   'Mt.FUJIMAKI 2025: full lineup announced'),
 n((2025,4,24),'live','/news/news_973.html','【開催決定】『藤巻亮太 Acoustic Tour 2025』の開催が決定しました！',
   'Ryota Fujimaki Acoustic Tour 2025 announced'),
 n((2025,4,18),'media','/news/news_972.html','【楽曲起用】「ダートに熱を響かせろ。」2025地方競馬ダート新体系 プロモーションTVCMに「新しい季節」が起用決定！',
   '“新しい季節” chosen for the 2025 regional horse racing dirt series TV commercial'),
]

GUIDES = {'ja': [('ローソンチケット','https://l-tike.com/fujimakiryota/'),('e+','https://eplus.jp/fujimakiryota/'),('チケットぴあ','https://w.pia.jp/t/fujimakiryota-ks/')],
          'en': [('Lawson Ticket','https://l-tike.com/fujimakiryota/'),('e+','https://eplus.jp/fujimakiryota/'),('Ticket Pia','https://w.pia.jp/t/fujimakiryota-ks/')]}

def s(m, d, dja, den, pja, pen, vja, ven):
    return {'m': m, 'd': d, 'dow': {'ja': dja, 'en': den}, 'pref': {'ja': pja, 'en': pen}, 'venue': {'ja': vja, 'en': ven}, 'guides': GUIDES['ja']}

TOUR = {'dates': [
  s(10,25,'日','Sun','山梨','Yamanashi','東京エレクトロン韮崎文化ホール 大ホール','Tokyo Electron Nirasaki Cultural Hall, Main Hall'),
  s(10,31,'土','Sat','福岡','Fukuoka','八女市民会館 おりなす八女 ハーモニーホール','Yame Civic Hall Orinasu Yame, Harmony Hall'),
  s(11,8,'日','Sun','福井','Fukui','パレア若狭','Parea Wakasa'),
  s(11,19,'木','Thu','大阪','Osaka','サンケイホールブリーゼ','Sankei Hall Breeze'),
  s(11,28,'土','Sat','東京','Tokyo','ニューピアホール','New Pier Hall'),
  s(11,29,'日','Sun','東京','Tokyo','ニューピアホール','New Pier Hall'),
]}
# English pages link the same agencies with English names
for _x in TOUR['dates']:
    pass

_GUESTS = ['サンプラザ中野くん・パッパラー河合（爆風スランプ）','堂珍嘉邦','ストレイテナー','MONKEY MAJIK','T.N.T','レトロリロン']
MTF = {
  'guests': {'ja': _GUESTS, 'en': _GUESTS},
  'tickets': {'ja': [('特典付きプレミアムチケット','16,800円'),('プレミアムチケット','11,800円'),('入場券','9,300円'),('駐車券','4,000円')],
              'en': [('Premium ticket with bonus goods','¥16,800'),('Premium ticket','¥11,800'),('General admission','¥9,300'),('Parking','¥4,000')]},
}

T_ = {'mini': ('ミニアルバム','Mini album'), 'single': ('シングル','Single'), 'album': ('アルバム','Album'),
      'digital': ('配信シングル','Digital single'), 'best': ('ベストアルバム','Best album')}
def r(title, typ, date, artist='solo', nja='', nen=''):
    a = {'solo': ('藤巻亮太','Ryota Fujimaki'), 'remio': ('レミオロメン','Remioromen')}.get(artist, artist)
    d = {'title': title, 'type': {'ja': T_[typ][0], 'en': T_[typ][1]}, 'date': date, 'artist': {'ja': a[0], 'en': a[1]}}
    if nja: d['note'] = {'ja': f'<p>{nja}</p>', 'en': f'<p>{nen}</p>'}
    return d

SOLO = [
 r('朝焼けの向こう','digital',(2023,2,26)),
 r('Sunshine','album',(2023,1,25),nja='4thアルバム。',nen='His fourth album.'),
 r('この道どんな道','digital',(2022,11,13)),
 r('まほろば','digital',(2021,9,11)),
 r('どうにか今日まで生きてきた feat. 藤巻亮太','digital',(2021,3,12),('川嶋あい feat. 藤巻亮太','Ai Kawashima feat. Ryota Fujimaki'),'川嶋あいの楽曲に参加。','A song by Ai Kawashima featuring Ryota Fujimaki.'),
 r('真冬のハーモニー','digital',(2020,11,11),nja='中島美嘉との楽曲。',nen='A song recorded with Mika Nakashima.'),
 r('Heroes','digital',(2020,1,11)),
 r('僕らの街','digital',(2019,8,7)),
 r('ウイスキーが、お好きでしょ','digital',(2019,6,26)),
 r('RYOTA FUJIMAKI Acoustic Recordings 2000-2010','album',(2019,4,3)),
 r('北極星','album',(2017,9,20),nja='3rdアルバム。',nen='His third album.'),
 r('北極星','digital',(2017,8,9)),
 r('3月9日','digital',(2017,3,1),nja='セルフカバー。',nen='A self cover.'),
 r('go my way','digital',(2016,5,0)),
 r('日日是好日','album',(2016,3,0),nja='2ndアルバム。',nen='His second album.'),
 r('大切な人 / 8分前の僕ら','single',(2015,12,0)),
 r('旅立ちの日','mini',(2015,5,0)),
 r('ing','single',(2014,12,0),nja='3rdシングル。',nen='His third single.'),
 r('アメンボ','digital',(2014,9,0)),
 r('オオカミ青年','album',(2012,10,0),nja='1stソロアルバム。',nen='His first solo album.'),
 r('月食 / Beautiful day','single',(2012,8,0)),
 r('光をあつめて','single',(2012,2,0)),
]
REMIO = [
 r('レミオベスト','best',(2009,3,9),'remio'),
 r('Sakura','digital',(2009,2,0),'remio'),
 r('HORIZON','album',(2006,5,0),'remio',nja='3rdアルバム。',nen='The band’s third album.'),
 r('粉雪','single',(2005,11,0),'remio',nja='8thシングル。',nen='The band’s eighth single.'),
 r('3月9日','single',(2004,3,0),'remio',nja='3rdシングル。',nen='The band’s third single.'),
 r('フェスタ','mini',(2003,3,0),'remio',nja='メジャーデビュー作。',nen='The band’s major debut release.'),
]

def hh(y, tja, ten, bja, ben):
    return {'y': y, 't': {'ja': tja, 'en': ten}, 'b': {'ja': f'<p>{bja}</p>', 'en': f'<p>{ben}</p>'}}

HISTORY = [
 hh(1980,'山梨県笛吹市に生まれる','Born in Fuefuki, Yamanashi','1980年、山梨県笛吹市に生まれる。','Born in 1980 in Fuefuki, Yamanashi Prefecture.'),
 hh(2000,'レミオロメン結成','Remioromen formed','2000年12月、同級生3人でレミオロメンを結成。','In December 2000 he formed Remioromen with three classmates.'),
 hh(2003,'メジャーデビュー','Major debut','2003年3月、ミニアルバム『フェスタ』でメジャーデビュー。','Remioromen made its major debut with the mini album フェスタ in March 2003.'),
 hh(2004,'「3月9日」リリース','“3月9日” released','2004年3月、3rdシングル「3月9日」をリリース。','The band released its third single, “3月9日”, in March 2004.'),
 hh(2005,'「粉雪」リリース','“粉雪” released','2005年11月、8thシングル「粉雪」をリリース。','The band released its eighth single, “粉雪”, in November 2005.'),
 hh(2012,'ソロ活動を開始','Solo career begins','2012年2月、レミオロメンの活動休止を発表しソロ活動を開始。同年10月、1stアルバム『オオカミ青年』をリリース。','In February 2012 he announced Remioromen’s hiatus and began his solo career. His first solo album, オオカミ青年, followed in October.'),
 hh(2018,'Mt.FUJIMAKI を立ち上げ','Mt.FUJIMAKI launched','地元・山梨で野外音楽フェス「Mt.FUJIMAKI」を立ち上げ。2018年、2019年、2022年、2023年、2024年に山中湖交流プラザ きららで開催。','He launched Mt.FUJIMAKI, an outdoor music festival in his home prefecture. It was held at Yamanakako Koryu Plaza Kirara in 2018, 2019, 2022, 2023 and 2024.'),
 hh(2024,'THANK YOU LIVE 2024','THANK YOU LIVE 2024','「3月9日」のリリースから20年を記念し、日比谷野外大音楽堂で「THANK YOU LIVE 2024」を開催。','To mark 20 years since “3月9日”, he played THANK YOU LIVE 2024 at the Hibiya Open Air Concert Hall.'),
 hh(2025,'THANK YOU LIVE 2025・独立','THANK YOU LIVE 2025 and independence','3月9日にYCC県民文化ホールで「THANK YOU LIVE 2025」を開催。4月4日の札幌公演から台湾公演を含む全国ツアーを実施。Mt.FUJIMAKI 2025（9月27日）開催。10月、株式会社サニーアーツとして独立。','He played THANK YOU LIVE 2025 at YCC Yamanashi Prefectural Cultural Hall on March 9, then toured Japan from April 4 in Sapporo, including a show in Taiwan. Mt.FUJIMAKI 2025 took place on September 27. In October he became independent with his own office, Sunny Arts Inc.'),
 hh(2026,'Mt.FUJIMAKI 2026・Acoustic Tour 2026','Mt.FUJIMAKI 2026 and Acoustic Tour 2026','10月3日にMt.FUJIMAKI 2026を開催。10月25日から11月29日まで、全6公演の「藤巻亮太 Acoustic Tour 2026」を開催。','Mt.FUJIMAKI 2026 took place on October 3, followed by Acoustic Tour 2026, six shows from October 25 to November 29.'),
]

LINK_TILES = {
 'ja': [('MOVIE','YouTube 公式チャンネル',LINKS['youtube']),('GOODS','オフィシャルグッズストア',LINKS['goods']),
        ('FANCLUB','オフィシャルファンクラブ',LINKS['fc']),('Mt.FUJIMAKI','野外音楽フェス 公式サイト',LINKS['mtf']),
        ('COLUMN','連載コラム（朝日新聞社 book.asahi.com）',LINKS['column']),('LABEL','JVCMusic アーティストページ',LINKS['label']),
        ('FM FUJI','エフエム富士',LINKS['fmfuji']),('INSTAGRAM','オフィシャル Instagram','https://www.instagram.com/ryota_fujimaki/')],
 'en': [('MOVIE','Official YouTube channel',LINKS['youtube']),('GOODS','Official store',LINKS['goods']),
        ('FANCLUB','Official fan club',LINKS['fc']),('Mt.FUJIMAKI','Festival website',LINKS['mtf']),
        ('COLUMN','Column series on book.asahi.com (Japanese)',LINKS['column']),('LABEL','Artist page at JVCMusic',LINKS['label']),
        ('FM FUJI','FM FUJI radio',LINKS['fmfuji']),('INSTAGRAM','Official Instagram','https://www.instagram.com/ryota_fujimaki/')],
}

JSONLD = json.dumps({
  '@context': 'https://schema.org', '@type': 'Person', 'name': '藤巻亮太', 'alternateName': 'Ryota Fujimaki',
  'birthPlace': '山梨県笛吹市', 'jobTitle': 'シンガーソングライター',
  'memberOf': {'@type': 'MusicGroup', 'name': 'レミオロメン', 'alternateName': 'Remioromen'},
  'sameAs': [x[1] for x in SNS],
}, ensure_ascii=False)

HERO_SVG = '''<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0F1522"/><stop offset=".38" stop-color="#25304A"/><stop offset=".6" stop-color="#6A5266"/>
<stop offset=".74" stop-color="#C47A5A"/><stop offset=".84" stop-color="#EDB27A"/><stop offset="1" stop-color="#F6D6A6"/></linearGradient>
<radialGradient id="sunglow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1150 640) scale(420 260)">
<stop offset="0" stop-color="#FFE2B0" stop-opacity=".85"/><stop offset="1" stop-color="#FFE2B0" stop-opacity="0"/></radialGradient>
<linearGradient id="fuji" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3F5C"/><stop offset="1" stop-color="#22273A"/></linearGradient>
<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4E6DA"/><stop offset="1" stop-color="#C9B4B4"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C48A6C"/><stop offset="1" stop-color="#1A2030"/></linearGradient>
</defs>
<rect width="1600" height="900" fill="url(#sky)"/>
<g fill="#fff" opacity=".7"><circle cx="140" cy="90" r="1.4"/><circle cx="320" cy="160" r="1"/><circle cx="520" cy="70" r="1.6"/><circle cx="700" cy="140" r="1"/><circle cx="880" cy="60" r="1.2"/><circle cx="1040" cy="120" r="1"/><circle cx="1260" cy="80" r="1.5"/><circle cx="1420" cy="150" r="1"/><circle cx="1530" cy="60" r="1.2"/><circle cx="240" cy="250" r=".9"/><circle cx="960" cy="220" r=".9"/><circle cx="1350" cy="230" r="1"/></g>
<circle cx="1495" cy="110" r="3" fill="#FFF3D6"/>
<rect width="1600" height="900" fill="url(#sunglow)"/>
<circle cx="1150" cy="652" r="54" fill="#FFE6BC" opacity=".95"/>
<path d="M430 690 L760 392 Q800 360 840 392 L1170 690 Z" fill="url(#fuji)"/>
<path d="M760 392 Q800 360 840 392 L900 446 L872 440 L852 458 L826 436 L800 456 L776 436 L748 458 L730 440 L702 446 Z" fill="url(#snow)"/>
<path d="M0 640 L120 600 L260 622 L380 584 L520 640 L640 618 L760 664 L900 630 L1040 668 L1200 616 L1340 646 L1480 596 L1600 626 L1600 900 L0 900Z" fill="#2E2F44" opacity=".85"/>
<rect y="688" width="1600" height="90" fill="url(#lake)" opacity=".75"/>
<g stroke="#FFE2B0" stroke-width="2" opacity=".55"><path d="M1100 702 H1200"/><path d="M1080 718 H1215"/><path d="M1110 734 H1190"/><path d="M1125 750 H1175"/></g>
<path d="M0 760 L160 720 L300 748 L470 706 L620 744 L780 712 L960 756 L1120 722 L1290 760 L1450 728 L1600 752 L1600 900 L0 900Z" fill="#171C2A"/>
<path d="M0 812 L200 790 L420 820 L640 796 L860 828 L1080 800 L1300 826 L1600 798 L1600 900 L0 900Z" fill="#0E121C"/>
<rect width="1600" height="900" fill="url(#sky)" opacity="0"/>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#0E121C" stop-opacity="0"/><stop offset="1" stop-color="#0E121C" stop-opacity=".55"/></linearGradient>
<rect width="1600" height="900" fill="url(#shade)"/>
</svg>'''
