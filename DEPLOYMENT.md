# 炎蔵 ENZŌ - Webサイト公開ガイド

このドキュメントでは、炎蔵 ENZŌのWebサイトを公開する方法を説明します。

## 📋 公開前チェックリスト

### 1. ファイルの確認
- [ ] index.html
- [ ] css/style.css
- [ ] js/script.js
- [ ] images/ (全15枚の画像)
- [ ] robots.txt
- [ ] sitemap.xml
- [ ] .htaccess
- [ ] 404.html

### 2. 設定の確認
- [ ] ドメイン名の決定（例: enzo-yakiniku.com）
- [ ] SSL証明書の取得（HTTPS化）
- [ ] Google Analytics / Search Console の設定準備

### 3. 画像の最適化
現在の画像は小さいサイズのため、公開前に高解像度の画像に差し替えることを推奨します。

## 🚀 公開方法

### 方法1: レンタルサーバー（推奨）

#### おすすめサーバー
1. **さくらのレンタルサーバ**
   - 料金: 月額524円〜
   - SSL証明書無料
   - 簡単インストール機能あり

2. **ロリポップ**
   - 料金: 月額220円〜
   - 初心者向け
   - WordPress併用可能

3. **エックスサーバー**
   - 料金: 月額990円〜
   - 高速・安定
   - 自動バックアップ

#### 公開手順

1. **レンタルサーバー契約**
   - 上記のいずれかのサーバーを契約
   - ドメインを取得（サーバーと同時契約可）

2. **SSL証明書の設定**
   - サーバー管理画面でSSL証明書を有効化
   - Let's Encrypt（無料）を使用可能

3. **ファイルのアップロード**
   - FTPソフト（FileZilla等）を使用
   - サーバーの公開ディレクトリ（通常`public_html`）にアップロード

   ```
   public_html/
   ├── index.html
   ├── 404.html
   ├── robots.txt
   ├── sitemap.xml
   ├── .htaccess
   ├── css/
   │   └── style.css
   ├── js/
   │   └── script.js
   └── images/
       └── (全画像)
   ```

4. **動作確認**
   - ブラウザでドメインにアクセス
   - すべてのセクションが正しく表示されるか確認
   - スマートフォンでも確認

### 方法2: 無料ホスティング（テスト用）

#### GitHub Pages
1. GitHubアカウント作成
2. リポジトリ作成
3. ファイルをプッシュ
4. Settings > Pages でGitHub Pagesを有効化

#### Netlify / Vercel
1. アカウント作成
2. プロジェクトをドラッグ&ドロップ
3. 自動デプロイ

## 🔧 公開後の設定

### 1. HTMLの修正
`index.html`の以下のURLを実際のドメインに変更してください：

```html
<!-- 変更前 -->
<meta property="og:url" content="https://enzo-yakiniku.com/">

<!-- 変更後（例） -->
<meta property="og:url" content="https://your-domain.com/">
```

### 2. Google Search Console 登録
1. https://search.google.com/search-console にアクセス
2. プロパティを追加
3. サイトマップを送信（sitemap.xml）

### 3. Google Analytics 設定（オプション）
1. https://analytics.google.com でプロパティ作成
2. トラッキングコードを取得
3. `index.html`の`</head>`前に追加

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

### 4. SNS連携
- Instagram: @enzo_yakiniku
- LINE公式: @enzo-osaka
- 各SNSでWebサイトURLを設定

## 📱 モバイル対応確認

以下のデバイスで表示確認を推奨：
- iPhone (Safari)
- Android (Chrome)
- iPad (Safari)

## 🔍 SEO最適化

### 実装済み
✅ メタタグ最適化
✅ OGPタグ（SNS共有）
✅ Schema.org構造化データ
✅ sitemap.xml
✅ robots.txt
✅ レスポンシブデザイン

### 追加推奨
- [ ] Google My Business登録
- [ ] 食べログ・ぐるなび等グルメサイト登録
- [ ] 口コミサイトでの情報更新

## 💰 費用目安

### 初期費用
- ドメイン取得: 年間1,000円〜
- レンタルサーバー初期費用: 0〜3,000円

### 月額費用
- レンタルサーバー: 220円〜1,000円
- SSL証明書: 無料（Let's Encrypt）

### 年間合計
約3,000円〜15,000円

## 🆘 トラブルシューティング

### 画像が表示されない
1. 画像ファイルのパスを確認
2. ファイル名が正しいか確認
3. FTPでアップロード完了しているか確認

### CSSが反映されない
1. ブラウザのキャッシュをクリア（Ctrl+Shift+R）
2. CSSファイルのパスを確認
3. .htaccessの設定を確認

### スマホで表示が崩れる
1. meta viewportタグがあるか確認
2. レスポンシブCSSが読み込まれているか確認

## 📞 サポート

技術的な質問や問題がある場合：
1. サーバー会社のサポートに問い合わせ
2. Web制作会社に依頼を検討

## 🔒 セキュリティ

### 推奨事項
- [ ] HTTPS化（必須）
- [ ] 定期的なバックアップ
- [ ] WordPressを使わない場合は特に問題なし
- [ ] FTPパスワードの管理

## 📊 アクセス解析

公開後1ヶ月で確認すべき指標：
- ページビュー数
- 訪問者数
- 予約ボタンのクリック数
- 電話番号のクリック数

---

**制作日**: 2024年11月10日
**プロジェクト**: 炎蔵 ENZŌ 公式Webサイト
**バージョン**: 1.0
