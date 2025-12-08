# 🏢 マンション管理規約レビューサービス

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://mansion-regulation-reviewer.streamlit.app)

国土交通省の「マンション標準管理規約」に基づき、既存のマンション管理規約をAIがレビューし、改訂案を提案するWebサービスです。

## 🌐 Webアプリケーション

**[📱 今すぐ使用する →](https://mansion-regulation-reviewer.streamlit.app)**

ブラウザから直接アクセスして、管理規約のレビューを行えます。Claude APIキーをお持ちの方は、すぐにご利用いただけます。



## ✨ 主な機能

- 📝 **既存規約の詳細分析** - アップロードされた管理規約を体系的にレビュー
- 🔍 **標準管理規約との自動比較** - 国土交通省の最新標準との差分を検出
- 🎯 **カスタマイズ提案** - マンションの特性（ペット可、民泊制限など）に応じた条項調整
- 📊 **差分表示と完全版出力** - 変更箇所を明示した改訂案と完全な規約文書を提供
- 💬 **対話型レビュー** - 要件を確認しながら段階的に進行

## 🚀 クイックスタート

### Webアプリ版（推奨）

1. **[Webアプリにアクセス](https://mansion-regulation-reviewer.streamlit.app)**
2. **Claude APIキーを設定**（初回のみ）
3. **マンション基本情報を入力**（種類、戸数、築年数など）
4. **管理規約ファイルをアップロード**（PDF/テキスト対応）
5. **AIレビューを実行**（1-2分で完了）
6. **結果を確認・ダウンロード**

### Claude Code スキル版

1. **Claude.aiでスキルを有効化**
2. **レビュー対象のマンション管理規約文書をアップロード**（PDF/テキスト/Markdown対応）
3. **対話式ヒアリングに回答**：
   - マンションの種類（単棟型/団地型/複合用途型）
   - 戸数規模、築年数
   - ペット飼育、民泊、賃貸などの運用方針
4. **レビュー結果と改訂提案を確認・調整**
5. **最終的な改訂規約文書を取得**

## 📋 対応形式

| 項目 | 対応形式 |
|------|---------|
| **入力** | PDF, テキスト, Markdown |
| **出力** | Markdown（差分表示付き）, テキスト（完全版） |

## 🏢 マンション種別ごとの対応

### 単棟型マンション
一つの建物で構成される標準的なマンション向けの規約を作成

### 団地型マンション
複数の棟で構成される団地型マンション特有の規定（団地管理組合、各棟管理組合など）に対応

### 複合用途型マンション
住宅と店舗・事務所が混在するマンションに適した規約を作成

## ⚙️ カスタマイズ対応項目

以下の項目について、マンションの運用方針に応じたカスタマイズを提案します：

- ✅ ペット飼育の可否と条件
- ✅ 民泊・短期賃貸の制限
- ✅ 専有部分の賃貸制限
- ✅ 駐車場・駐輪場の利用規定
- ✅ 専有部分の用途制限
- ✅ 修繕積立金・管理費の規定
- ✅ 理事会・総会の運営ルール
- ✅ 使用細則の規定

## 📖 参照する法令・ガイドライン

- 建物の区分所有等に関する法律（区分所有法）
- [マンション標準管理規約（国土交通省）](https://www.mlit.go.jp/jutakukentiku/house/mansionkiyaku.html)
  - 単棟型標準管理規約
  - 団地型標準管理規約
  - 複合用途型標準管理規約
  - 標準管理規約コメント

## 💡 出力例

### 差分表示の例

```markdown
## 第12条（ペットの飼育）

**現行規約:**
> ペットの飼育は禁止する。

**標準管理規約:**
> 区分所有者は、その専有部分において、犬、猫等のペットを飼育してはならない。

**差異の内容:**
現行規約はシンプルな禁止規定。標準管理規約も同様の趣旨。

**評価:**
⚠️ 要検討（理由：居住者からペット飼育の要望がある場合、条件付き許可の検討が必要）

**改訂提案:**
> 区分所有者は、別に定める「ペット飼育規則」を遵守することにより、専有部分において小型犬又は猫を飼育することができる。ただし、飼育可能な数は各住戸につき2頭（匹）までとする。

**根拠・理由:**
近年の居住者ニーズを考慮し、明確なルールの下でペット飼育を認めることで、無断飼育やトラブルを防止できます。ペット飼育規則（使用細則）で詳細を規定します。
```

## ⚠️ 注意事項

### 法的効力について
このスキルが提供する改訂案は**参考情報**です。最終的な規約改訂には以下が必要です：

1. 管理組合総会での承認（区分所有法に基づく特別決議が必要な場合あり）
2. 必要に応じて弁護士などの専門家による法的レビュー
3. 区分所有者への適切な周知・説明

### 標準管理規約からの逸脱
マンションの特性に応じて標準管理規約から逸脱する場合、その妥当性と法的リスクを十分に検討してください。

### 使用細則の整備
規約の改訂に伴い、以下のような使用細則の作成・改訂が必要になる場合があります：
- ペット飼育規則
- 駐車場使用規則
- 専有部分の賃貸に関する規則
- リフォーム工事規則

## 🔧 トラブルシューティング

### PDFが読み込めない場合
- PDFファイルが画像スキャンの場合、OCR処理済みのPDFに変換してください
- または、テキストを抽出してテキストファイルとしてアップロードしてください

### 標準管理規約が取得できない場合
- インターネット接続を確認してください
- 国土交通省のウェブサイトがメンテナンス中の可能性があります

## 🚀 Streamlit アプリのデプロイ方法

### Streamlit Community Cloud でのデプロイ

1. **GitHubリポジトリをフォーク**
   ```bash
   git clone https://github.com/sahan-co/mansion-regulation-reviewer.git
   cd mansion-regulation-reviewer
   ```

2. **Streamlit Community Cloud でアプリ作成**
   - [share.streamlit.io](https://share.streamlit.io) にアクセス
   - GitHubアカウントでログイン
   - "New app" をクリック
   - リポジトリを選択: `your-username/mansion-regulation-reviewer`
   - Main file path: `streamlit_app.py`
   - "Deploy!" をクリック

3. **Claude API キーの設定**
   - デプロイ後、アプリの設定画面で "Secrets" タブを開く
   - 以下を追加:
     ```toml
     ANTHROPIC_API_KEY = "your-actual-claude-api-key"
     ```
   - "Save" をクリック

### ローカル開発

```bash
# 依存関係インストール
pip install -r requirements.txt

# Secrets設定
# .streamlit/secrets.toml を編集してAPIキーを設定

# アプリ起動
streamlit run streamlit_app.py
```

## 📦 ファイル構成

```
mansion-regulation-reviewer/
├── README.md                    # このファイル
├── LICENSE                     # MITライセンス
├── streamlit_app.py           # Streamlit Webアプリ
├── requirements.txt           # Python依存関係
├── sample_regulation.txt      # テスト用サンプル規約
├── .streamlit/
│   └── secrets.toml          # API設定（ローカル用）
├── .gitignore                # Git除外設定
├── manifest.yaml             # Claude Code スキル設定
└── prompts/
    └── main.md              # Claude Code スキル実行ロジック
```

## 🤝 コントリビューション

バグ報告や機能リクエストは、[Issues](https://github.com/sahan-co/mansion-regulation-reviewer/issues)にお寄せください。

プルリクエストも歓迎します！

## 📄 ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は[LICENSE](LICENSE)ファイルをご覧ください。

### 参照データについて

このスキルは国土交通省が公開する「マンション標準管理規約」を参照します。

**出典**: [国土交通省ウェブサイト - マンション標準管理規約](https://www.mlit.go.jp/jutakukentiku/house/mansionkiyaku.html)

国土交通省のコンテンツは[政府標準利用規約（第1.0版）](https://www.digital.go.jp/resources/open_data/public_data_license_v1.0)に基づき利用しており、出典を明記することで商用利用を含む自由な利用が認められています。

## 👨‍💻 作者

[Sahan Co.](https://github.com/sahan-co)

## 📚 関連リンク

- [国土交通省 - マンション標準管理規約](https://www.mlit.go.jp/jutakukentiku/house/mansionkiyaku.html)
- [建物の区分所有等に関する法律（区分所有法）](https://elaws.e-gov.go.jp/document?lawid=337AC0000000069)

---

**バージョン**: 1.0.0
**最終更新**: 2025年12月
