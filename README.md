# 🌺 OkiFes - 沖縄イベント検索アプリ

## 📌 概要

OkiFesは、沖縄県内で開催されるイベント情報を検索・閲覧できるWebアプリケーションです。

沖縄のイベント情報を分かりやすく掲載し、地域のイベントをより身近に感じてもらうことを目的として制作しました。


## 🖥️ アプリ画面

### 🏠 トップページ
沖縄らしい背景画像を使用し、アプリのコンセプトを表現しています。

![OkiFes ホーム画面](static/images/home.png)

### 📅 イベント一覧
イベントの画像・開催場所・開催日を一覧で確認できます。

![OkiFes イベント一覧](static/images/event-list.png)

## 🛠️ 使用技術

| 分類 | 技術 |
|---|---|
| フロントエンド | HTML / CSS / JavaScript |
| CSSフレームワーク | Bootstrap |
| バックエンド | Python / Flask |
| データベース | SQLite |
| ORM | Flask-SQLAlchemy |
| ユーザー認証 | Flask-Login |
| セキュリティ | Flask-WTF / CSRF対策 |
| 開発環境 | macOS / VS Code |

## ✨ 主な機能

### 👤 一般ユーザー向け

- イベント一覧表示
- イベント詳細表示
- ユーザー新規登録
- ログイン・ログアウト

### 🔐 管理者向け

- イベントの新規登録
- イベント情報の編集
- イベントの削除
- 管理者権限による操作制限

## 🔒 セキュリティ対策

安全性を意識し、以下の対策を実装しています。

- パスワードのハッシュ化
- ログイン認証
- 管理者権限の確認
- CSRF対策
- 入力値の検証
- セッションCookieのセキュリティ設定

## 📂 ディレクトリ構成

```text
OkiFes/
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   │   ├── eisa.png
│   │   ├── event-list.png
│   │   ├── fireworks.png
│   │   ├── hero.png
│   │   ├── home.png
│   │   └── night_market.png
│   └── js/
│       └── script.js
├── templates/
│   ├── admin.html
│   ├── base.html
│   ├── create_event.html
│   ├── edit_event.html
│   ├── event_detail.html
│   ├── event_list.html
│   ├── index.html
│   ├── login.html
│   ├── profile.html
│   └── register.html
├── .gitignore
├── app.py
├── config.example.py
├── make_admin.py
├── manage_events.py
├── migrate_admin.py
├── models.py
├── README.md
└── requirements.txt
```

※ `venv/`、データベースファイル、秘密情報などはGitHubに登録しないようにしています。

## 🚀 起動方法

### 1. リポジトリを取得

```bash
git clone リポジトリURL
cd OkiFes
```

### 2. 仮想環境を作成

```bash
python3 -m venv venv
```

### 3. 仮想環境を有効化

```bash
source venv/bin/activate
```

### 4. 必要なライブラリをインストール

```bash
pip install -r requirements.txt
```

### 5. 環境設定

`config.py` の設定を確認し、SECRET_KEYなどの必要な設定を行ってください。

秘密鍵などの機密情報は、GitHubなどの公開リポジトリに登録しないでください。

### 6. アプリケーションを起動

```bash
python app.py
```

### 7. ブラウザでアクセス

```text
http://127.0.0.1:5000/
```

## 🧪 テスト・動作確認

品質向上を目的として、以下の項目を確認します。

| 確認項目 | 確認内容 |
|---|---|
| ユーザー登録 | 新規アカウントを登録できるか |
| ログイン | 正しい認証情報でログインできるか |
| ログアウト | ログアウト後にログイン状態が解除されるか |
| イベント表示 | イベント一覧・詳細が正しく表示されるか |
| 管理者権限 | 一般ユーザーが管理者機能を利用できないか |
| イベント管理 | 管理者が登録・編集・削除できるか |
| 入力値検証 | 不正な入力値が適切に制限されるか |
| CSRF対策 | 不正なPOSTリクエストが拒否されるか |

※ テスト結果は実際に動作確認した内容に合わせて更新します。

## 🎯 制作目的・学習内容

本アプリケーションの制作を通じて、Flaskを使用したWebアプリケーション開発、データベース操作、ユーザー認証、管理者権限管理などを学習しました。

また、入力値の検証やCSRF対策など、セキュリティを意識した実装にも取り組みました。

開発を通じて、単に機能を実装するだけでなく、ユーザーが安全かつ快適に利用できるアプリケーションを作ることの重要性を学びました。

今後も機能改善やテストを継続し、アプリケーションの品質向上を目指します。

---

**OkiFes - 沖縄のイベントをもっと身近に。** 🌺