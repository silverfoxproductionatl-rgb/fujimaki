# 藤巻亮太 オフィシャルサイト リニューアル提案（fujimakiryota.com）

Silver Fox Production ATL, Inc. によるリニューアルのデザイン提案用サンプルです。検索エンジンには登録されない設定（noindex / robots.txt）です。

- 公開URL: https://silverfoxproductionatl-rgb.github.io/fujimaki/
- 元サイト: https://www.fujimakiryota.com/

## 構成
- 静的HTML / CSS / JavaScript（フレームワークなし）
- `build/content.py` … ニュース、ライブ、プロフィール、作品などの全コンテンツ（日本語・英語）
- `build/build.py` … HTML生成。CSS・JSのURLに内容ハッシュ（`?v=`）を付けてキャッシュ対策
- `assets/js/site.js` … 共通カードUI（拡大表示、スワイプ・マウスドラッグ・矢印キーでの切り替え、下スワイプ・外側クリック・Escで閉じる、スクロール位置の保持）
- `assets/css/style.css` … デザイン全体
- 日本語: `/`、英語: `/en/`

## 更新方法
1. `build/content.py` の内容を編集
2. `python3 build/build.py` を実行（Python 3.10以上）
3. コミットして `main` に push すると GitHub Pages に自動反映

## 写真について（自動表示）
`assets/img/photos/` に決められた名前で写真を置くと、ビルド不要で自動的に表示されます（.jpg / .jpeg / .png / .webp）。
名前の一覧は `assets/img/photos/PHOTO_LIST.txt` を参照。例：`hero.jpg`（トップ背景）、`profile.jpg`（アーティスト写真）、`tour2026.jpg`、`mtfujimaki2026.jpg`、`disc-20230125.jpg`（ジャケット、発売日）。
GitHub上で assets/img/photos を開き「Add file → Upload files」でアップロードすれば、1〜2分で公開サイトに反映されます。

## 正式公開時
- 全ページの `<meta name="robots" content="noindex, nofollow">` と `robots.txt` の `Disallow: /` を削除
- 独自ドメインにする場合は `build/build.py` の `BASE` を `''`、`SITE` を本番URLに変更
- 現行URL（/news/news_XXX.html など）からのリダイレクト計画を作成
